cmake_minimum_required(VERSION 3.20)
project(soda_engine VERSION 0.2.0 LANGUAGES CXX)
find_package(Threads REQUIRED)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

add_library(soda_engine SHARED src/main.cpp)
target_link_libraries(soda_engine PRIVATE Threads::Threads)
set_target_properties(soda_engine PROPERTIES
  OUTPUT_NAME "soda_engine"
  RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
  LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
  ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
)
if(MSVC)
  target_compile_options(soda_engine PRIVATE /W4 /O2)
else()
  target_compile_options(soda_engine PRIVATE -Wall -Wextra -Wpedantic -O3 -DNDEBUG)
endif()
