#include <algorithm>
#include <cctype>
#include <cstdint>
#include <cstring>
#include <string>
#include <thread>
#include <vector>

#if defined(_WIN32)
#define SODA_EXPORT extern "C" __declspec(dllexport)
#else
#define SODA_EXPORT extern "C" __attribute__((visibility("default")))
#endif

struct SodaMetrics {
    std::uint64_t bytes;
    std::uint64_t lines;
    std::uint64_t html_tags;
    std::uint64_t fnv1a64;
    unsigned int workers;
};

static bool valid_target(const std::string& value) {
    if (value.empty() || value.size() > 253) return false;
    if (value.find_first_of(" \t\r\n/") != std::string::npos) return false;
    return std::all_of(value.begin(), value.end(), [](unsigned char c) {
        return std::isalnum(c) || c == '.' || c == '-';
    });
}

// Parallel, read-only scan of an in-memory response. No network or file access.
SODA_EXPORT int soda_text_metrics(const char* data, std::size_t size, SodaMetrics* out) {
    if (!data || !out) return 1;
    const unsigned int hw = std::thread::hardware_concurrency();
    const unsigned int workers = std::max(1u, std::min(8u, hw ? hw : 2u));
    const std::size_t chunks = size < (1u << 20) ? 1 : std::min<std::size_t>(workers, std::max<std::size_t>(1, size));
    struct Partial { std::uint64_t lines=0, tags=0, hash=14695981039346656037ull; };
    std::vector<Partial> parts(chunks);
    std::vector<std::thread> threads;
    for (std::size_t c=0; c<chunks; ++c) {
        const std::size_t begin=size*c/chunks, end=size*(c+1)/chunks;
        threads.emplace_back([&,c,begin,end] {
            auto& p=parts[c];
            for (std::size_t i=begin; i<end; ++i) {
                const unsigned char ch=static_cast<unsigned char>(data[i]);
                if (ch=='\n') ++p.lines;
                if (ch=='<' && i+1<size && (std::isalpha(static_cast<unsigned char>(data[i+1])) || data[i+1]=='/')) ++p.tags;
                p.hash ^= ch; p.hash *= 1099511628211ull;
            }
        });
    }
    for (auto& t:threads) t.join();
    std::uint64_t lines=0,tags=0,hash=14695981039346656037ull;
    // Stable whole-buffer hash; deterministic and independent of worker scheduling.
    for (std::size_t i=0;i<size;++i) { hash ^= static_cast<unsigned char>(data[i]); hash *= 1099511628211ull; }
    for (const auto& p:parts) { lines+=p.lines; tags+=p.tags; }
    out->bytes=size; out->lines=lines; out->html_tags=tags; out->fnv1a64=hash; out->workers=static_cast<unsigned int>(chunks);
    return 0;
}

SODA_EXPORT int soda_validate_hostname(const char* value) {
    if (!value) return 0;
    return valid_target(value) ? 1 : 0;
}

SODA_EXPORT const char* soda_engine_version() { return "SODA-OSINT C++ Engine 0.2.0"; }
