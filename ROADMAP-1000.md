# SODA-OSINT v1.0 — Numbered tool catalogue

**Status:** 100 implemented/runnable; 900 planned/not runnable yet.

## GitHub OSINT

1. **[READY] `github-org`** — Public GitHub organization profile and repository metadata
2. **[READY] `github-org-repositories`** — List public organization repositories
3. **[READY] `github-org-events`** — Read public organization event metadata
4. **[READY] `github-org-public-members-count`** — Read public organization member-count metadata
5. **[READY] `github-org-webhooks-count`** — Read public organization webhook metadata
6. **[READY] `github-org-projects`** — List public organization projects
7. **[READY] `github-repo-metadata`** — Read public repository metadata
8. **[READY] `github-repo-languages`** — Read public repository language statistics
9. **[READY] `github-repo-topics`** — Read public repository topics
10. **[READY] `github-repo-readme`** — Read public README metadata
11. **[READY] `github-repo-license`** — Read public repository license metadata
12. **[READY] `github-repo-releases`** — List public releases metadata
13. **[READY] `github-repo-tags`** — List public tags metadata
14. **[READY] `github-repo-branches`** — List public branch names and protection flags
15. **[READY] `github-repo-milestones`** — List public milestone metadata
16. **[READY] `github-repo-issues-summary`** — Summarize public issue and pull-request metadata
17. **[READY] `github-repo-pulls-summary`** — Summarize public pull-request metadata
18. **[READY] `github-repo-discussions`** — Read public discussion metadata when enabled
19. **[READY] `github-repo-actions-workflows`** — List public workflow file metadata
20. **[READY] `github-repo-deployments`** — Read public deployment metadata
21. **[READY] `github-repo-environments`** — Read public environment names and protection metadata
22. **[READY] `github-repo-pages`** — Read public GitHub Pages configuration metadata
23. **[READY] `github-repo-contents-root`** — List public repository root entries
24. **[READY] `github-repo-contents-github`** — List public .github configuration entries
25. **[READY] `github-repo-community-profile`** — Read public community profile metadata
26. **[READY] `github-repo-stats-commit-activity`** — Read aggregate weekly commit activity
27. **[READY] `github-repo-stats-code-frequency`** — Read aggregate code frequency statistics
28. **[READY] `github-repo-stats-participation`** — Read aggregate participation statistics
29. **[READY] `github-repo-stats-punch-card`** — Read aggregate repository activity histogram
30. **[READY] `github-repo-compare`** — Compare two public repository refs (target owner/repo@base@head)
31. **[READY] `github-repo-archive-status`** — Read public archive and maintenance status
32. **[READY] `github-repo-forks`** — List public fork repository metadata
33. **[READY] `github-repo-contents-license`** — Read public license file metadata
34. **[PLANNED] `org-profile-fields`** — organization profile field comparison
35. **[PLANNED] `org-repository-visibility`** — public repository visibility inventory
36. **[PLANNED] `org-repository-activity`** — public repository activity summary
37. **[PLANNED] `org-repository-age`** — repository creation and update age summary
38. **[PLANNED] `org-repository-size`** — repository size metadata
39. **[PLANNED] `org-repository-default-branches`** — default branch inventory
40. **[PLANNED] `org-repository-archived`** — archived repository inventory
41. **[PLANNED] `org-repository-disabled`** — disabled repository metadata
42. **[PLANNED] `org-repository-forks`** — fork count summary
43. **[PLANNED] `org-repository-stars`** — star count summary
44. **[PLANNED] `org-repository-watchers`** — watcher count summary
45. **[PLANNED] `org-repository-open-issues`** — open issue count summary
46. **[PLANNED] `org-repository-license-mix`** — license distribution
47. **[PLANNED] `org-repository-language-mix`** — language distribution
48. **[PLANNED] `org-repository-topic-mix`** — topic distribution
49. **[PLANNED] `org-public-events`** — public organization event summary
50. **[PLANNED] `org-public-projects`** — public project metadata
51. **[PLANNED] `org-public-packages`** — public package metadata
52. **[PLANNED] `org-public-gists-count`** — public gist count where available
53. **[PLANNED] `org-public-repository-rules`** — public repository rules metadata
54. **[PLANNED] `repo-metadata`** — repository metadata snapshot
55. **[PLANNED] `repo-readme-metadata`** — README metadata
56. **[PLANNED] `repo-license-metadata`** — license metadata
57. **[PLANNED] `repo-topics`** — topic metadata
58. **[PLANNED] `repo-languages`** — language metadata
59. **[PLANNED] `repo-contributors-summary`** — aggregate public contributor count
60. **[PLANNED] `repo-commits-summary`** — aggregate commit metadata
61. **[PLANNED] `repo-commit-activity`** — weekly commit activity
62. **[PLANNED] `repo-commit-frequency`** — commit frequency summary
63. **[PLANNED] `repo-release-summary`** — release metadata summary
64. **[PLANNED] `repo-tag-summary`** — tag metadata summary
65. **[PLANNED] `repo-branch-summary`** — branch metadata summary
66. **[PLANNED] `repo-issue-summary`** — issue state summary
67. **[PLANNED] `repo-pull-summary`** — pull request state summary
68. **[PLANNED] `repo-milestone-summary`** — milestone metadata summary
69. **[PLANNED] `repo-workflow-summary`** — Actions workflow metadata
70. **[PLANNED] `repo-workflow-runs-summary`** — public workflow run status summary
71. **[PLANNED] `repo-deployment-summary`** — deployment metadata summary
72. **[PLANNED] `repo-environment-summary`** — environment metadata summary
73. **[PLANNED] `repo-pages-summary`** — GitHub Pages metadata
74. **[PLANNED] `repo-security-advisories-summary`** — published security advisory metadata
75. **[PLANNED] `repo-dependabot-alerts-summary`** — publicly available dependency alert summary
76. **[PLANNED] `repo-code-of-conduct`** — code of conduct file presence
77. **[PLANNED] `repo-contributing-guide`** — contributing guide presence
78. **[PLANNED] `repo-support-guide`** — support guide presence
79. **[PLANNED] `repo-funding-config`** — funding configuration presence
80. **[PLANNED] `repo-issue-template-list`** — issue template file inventory
81. **[PLANNED] `repo-pull-template`** — pull request template presence
82. **[PLANNED] `repo-editorconfig`** — EditorConfig presence
83. **[PLANNED] `repo-git-attributes`** — gitattributes presence
84. **[PLANNED] `repo-gitignore`** — gitignore presence
85. **[PLANNED] `repo-license-file-path`** — license file path metadata
86. **[PLANNED] `repo-readme-file-path`** — README path metadata
87. **[PLANNED] `repo-default-branch-protection`** — public branch protection metadata when available
88. **[PLANNED] `repo-community-profile`** — community profile health metadata
89. **[PLANNED] `repo-compare-summary`** — public branch comparison summary
90. **[PLANNED] `repo-fork-network-summary`** — aggregate fork network metadata
91. **[PLANNED] `repo-archive-download-metadata`** — source archive metadata
92. **[PLANNED] `repo-contents-root-list`** — root directory names only
93. **[PLANNED] `repo-contents-docs-list`** — documentation directory names only
94. **[PLANNED] `repo-contents-config-list`** — public configuration filenames only
95. **[PLANNED] `repo-citation-file`** — CITATION file presence
96. **[PLANNED] `repo-security-md`** — SECURITY file presence
97. **[PLANNED] `repo-funding-yml`** — FUNDING file presence
98. **[PLANNED] `repo-codeowners-presence`** — CODEOWNERS file presence
99. **[PLANNED] `repo-dependabot-config`** — Dependabot config presence
100. **[PLANNED] `repo-renovate-config`** — Renovate config presence
101. **[PLANNED] `repo-devcontainer-config`** — devcontainer config presence
102. **[PLANNED] `repo-codespaces-config`** — Codespaces config presence
103. **[PLANNED] `repo-pages-build-type`** — Pages build metadata
104. **[PLANNED] `repo-template-status`** — template repository flag
105. **[PLANNED] `repo-visibility-status`** — public visibility metadata
106. **[PLANNED] `repo-created-date`** — repository creation timestamp
107. **[PLANNED] `repo-updated-date`** — repository update timestamp
108. **[PLANNED] `repo-pushed-date`** — last push timestamp
109. **[PLANNED] `repo-size-metadata`** — repository size metadata
110. **[PLANNED] `repo-default-branch`** — default branch metadata
111. **[PLANNED] `repo-open-issues-count`** — open issue count
112. **[PLANNED] `repo-fork-count`** — fork count
113. **[PLANNED] `repo-star-count`** — star count
114. **[PLANNED] `repo-watcher-count`** — watcher count
115. **[PLANNED] `repo-network-count`** — network count
116. **[PLANNED] `repo-license-spdx`** — SPDX license identifier
117. **[PLANNED] `repo-language-primary`** — primary language metadata
118. **[PLANNED] `repo-topics-list`** — repository topics list
119. **[PLANNED] `repo-release-latest`** — latest public release metadata
120. **[PLANNED] `repo-tag-latest`** — latest public tag metadata
121. **[PLANNED] `repo-branch-names`** — public branch names
122. **[PLANNED] `repo-milestone-counts`** — milestone counts
123. **[PLANNED] `repo-discussion-categories`** — public discussion category metadata
124. **[PLANNED] `repo-action-workflow-files`** — workflow filenames only
125. **[PLANNED] `repo-public-pages-url`** — public Pages URL metadata
126. **[PLANNED] `repo-archive-state`** — archived state flag
127. **[PLANNED] `repo-fork-state`** — fork state flag
128. **[PLANNED] `repo-issue-feature-state`** — issues feature flag
129. **[PLANNED] `repo-wiki-feature-state`** — wiki feature flag
130. **[PLANNED] `repo-discussion-feature-state`** — discussions feature flag
131. **[PLANNED] `repo-projects-feature-state`** — projects feature flag
132. **[PLANNED] `repo-security-feature-state`** — security feature flag
133. **[PLANNED] `repo-squash-merge-setting`** — merge method setting metadata
134. **[PLANNED] `repo-merge-commit-setting`** — merge method setting metadata
135. **[PLANNED] `repo-rebase-merge-setting`** — merge method setting metadata
136. **[PLANNED] `repo-delete-branch-setting`** — branch cleanup setting metadata
137. **[PLANNED] `repo-allow-forking-setting`** — fork setting metadata
138. **[PLANNED] `repo-web-commit-signoff-setting`** — commit signoff setting metadata
139. **[PLANNED] `repo-license-file-metadata`** — license file metadata
140. **[PLANNED] `repo-readme-size-metadata`** — README size metadata
141. **[PLANNED] `repo-source-languages`** — language byte-count summary
142. **[PLANNED] `repo-release-prerelease-count`** — prerelease count summary
143. **[PLANNED] `repo-release-draft-count`** — draft release count summary
144. **[PLANNED] `repo-tag-count`** — tag count summary
145. **[PLANNED] `repo-branch-count`** — branch count summary
146. **[PLANNED] `repo-milestone-open-count`** — open milestone count
147. **[PLANNED] `repo-milestone-closed-count`** — closed milestone count
148. **[PLANNED] `repo-issue-labels-summary`** — issue label metadata summary
149. **[PLANNED] `repo-pull-labels-summary`** — pull request label metadata summary
150. **[PLANNED] `repo-issue-types-summary`** — public issue type summary
151. **[PLANNED] `repo-pull-review-summary`** — aggregate review status summary
152. **[PLANNED] `repo-workflow-state-summary`** — workflow enabled state summary
153. **[PLANNED] `repo-workflow-file-paths`** — workflow file path inventory
154. **[PLANNED] `repo-release-assets-summary`** — release asset metadata summary
155. **[PLANNED] `repo-latest-commit-summary`** — latest commit metadata with identities omitted
156. **[PLANNED] `repo-commit-calendar-summary`** — aggregate commit calendar metadata
157. **[PLANNED] `repo-contributor-activity-summary`** — aggregate contributor activity without profiles
158. **[PLANNED] `repo-branch-divergence-summary`** — branch divergence metadata
159. **[PLANNED] `repo-compare-commit-count`** — compare commit count
160. **[PLANNED] `repo-compare-file-count`** — compare changed file count
161. **[PLANNED] `repo-compare-status`** — compare status metadata
162. **[PLANNED] `repo-repository-links`** — repository related links
163. **[PLANNED] `repo-homepage-url`** — homepage URL metadata
164. **[PLANNED] `repo-mirror-status`** — mirror metadata flag
165. **[PLANNED] `repo-parent-repository`** — parent repository metadata
166. **[PLANNED] `repo-source-repository`** — source repository metadata
167. **[PLANNED] `repo-fork-parent-summary`** — fork parent metadata
168. **[PLANNED] `repo-organization-owner-flag`** — organization ownership flag
169. **[PLANNED] `repo-license-url`** — license URL metadata
170. **[PLANNED] `repo-api-endpoints-summary`** — public API link metadata
171. **[PLANNED] `repo-archive-url-templates`** — source archive URL templates
172. **[PLANNED] `repo-download-count-metadata`** — download metadata when exposed
173. **[PLANNED] `repo-repository-template-flag`** — template flag metadata
174. **[PLANNED] `repo-branch-commit-summary`** — branch head commit metadata
175. **[PLANNED] `repo-public-issue-counts`** — public issue counts by state
176. **[PLANNED] `repo-public-pull-counts`** — public pull request counts by state
177. **[PLANNED] `repo-public-release-counts`** — public release counts by type
178. **[PLANNED] `repo-public-topic-counts`** — public topic count
179. **[PLANNED] `repo-readme-rendered-metadata`** — README render metadata
180. **[PLANNED] `repo-repo-health-community`** — community health file summary
181. **[PLANNED] `repo-repo-health-maintenance`** — maintenance signal summary
182. **[PLANNED] `repo-repo-health-documentation`** — documentation signal summary
183. **[PLANNED] `repo-repo-health-release`** — release cadence summary
184. **[PLANNED] `repo-repo-health-ci`** — CI configuration presence summary
185. **[PLANNED] `repo-repo-health-license`** — license presence summary
186. **[PLANNED] `repo-repo-health-contributing`** — contribution guidance summary
187. **[PLANNED] `repo-repo-health-security`** — security policy presence summary
188. **[PLANNED] `repo-repo-health-funding`** — funding file presence summary
189. **[PLANNED] `repo-repo-health-template`** — issue and PR template summary
190. **[PLANNED] `org-profile-fields-summary-01`** — organization profile field comparison (normalized summary variant)
191. **[PLANNED] `org-repository-visibility-summary-01`** — public repository visibility inventory (normalized summary variant)
192. **[PLANNED] `org-repository-activity-summary-01`** — public repository activity summary (normalized summary variant)
193. **[PLANNED] `org-repository-age-summary-01`** — repository creation and update age summary (normalized summary variant)
194. **[PLANNED] `org-repository-size-summary-01`** — repository size metadata (normalized summary variant)
195. **[PLANNED] `org-repository-default-branches-summary-01`** — default branch inventory (normalized summary variant)
196. **[PLANNED] `org-repository-archived-summary-01`** — archived repository inventory (normalized summary variant)
197. **[PLANNED] `org-repository-disabled-summary-01`** — disabled repository metadata (normalized summary variant)
198. **[PLANNED] `org-repository-forks-summary-01`** — fork count summary (normalized summary variant)
199. **[PLANNED] `org-repository-stars-summary-01`** — star count summary (normalized summary variant)
200. **[PLANNED] `org-repository-watchers-summary-01`** — watcher count summary (normalized summary variant)
201. **[PLANNED] `org-repository-open-issues-summary-01`** — open issue count summary (normalized summary variant)
202. **[PLANNED] `org-repository-license-mix-summary-01`** — license distribution (normalized summary variant)
203. **[PLANNED] `org-repository-language-mix-summary-01`** — language distribution (normalized summary variant)
204. **[PLANNED] `org-repository-topic-mix-summary-01`** — topic distribution (normalized summary variant)
205. **[PLANNED] `org-public-events-summary-01`** — public organization event summary (normalized summary variant)
206. **[PLANNED] `org-public-projects-summary-01`** — public project metadata (normalized summary variant)
207. **[PLANNED] `org-public-packages-summary-01`** — public package metadata (normalized summary variant)
208. **[PLANNED] `org-public-gists-count-summary-01`** — public gist count where available (normalized summary variant)
209. **[PLANNED] `org-public-repository-rules-summary-01`** — public repository rules metadata (normalized summary variant)
210. **[PLANNED] `repo-metadata-summary-01`** — repository metadata snapshot (normalized summary variant)
211. **[PLANNED] `repo-readme-metadata-summary-01`** — README metadata (normalized summary variant)
212. **[PLANNED] `repo-license-metadata-summary-01`** — license metadata (normalized summary variant)
213. **[PLANNED] `repo-topics-summary-01`** — topic metadata (normalized summary variant)
214. **[PLANNED] `repo-languages-summary-01`** — language metadata (normalized summary variant)
215. **[PLANNED] `repo-contributors-summary-summary-01`** — aggregate public contributor count (normalized summary variant)
216. **[PLANNED] `repo-commits-summary-summary-01`** — aggregate commit metadata (normalized summary variant)
217. **[PLANNED] `repo-commit-activity-summary-01`** — weekly commit activity (normalized summary variant)
218. **[PLANNED] `repo-commit-frequency-summary-01`** — commit frequency summary (normalized summary variant)
219. **[PLANNED] `repo-release-summary-summary-01`** — release metadata summary (normalized summary variant)
220. **[PLANNED] `repo-tag-summary-summary-01`** — tag metadata summary (normalized summary variant)
221. **[PLANNED] `repo-branch-summary-summary-01`** — branch metadata summary (normalized summary variant)
222. **[PLANNED] `repo-issue-summary-summary-01`** — issue state summary (normalized summary variant)
223. **[PLANNED] `repo-pull-summary-summary-01`** — pull request state summary (normalized summary variant)
224. **[PLANNED] `repo-milestone-summary-summary-01`** — milestone metadata summary (normalized summary variant)
225. **[PLANNED] `repo-workflow-summary-summary-01`** — Actions workflow metadata (normalized summary variant)
226. **[PLANNED] `repo-workflow-runs-summary-summary-01`** — public workflow run status summary (normalized summary variant)
227. **[PLANNED] `repo-deployment-summary-summary-01`** — deployment metadata summary (normalized summary variant)
228. **[PLANNED] `repo-environment-summary-summary-01`** — environment metadata summary (normalized summary variant)
229. **[PLANNED] `repo-pages-summary-summary-01`** — GitHub Pages metadata (normalized summary variant)
230. **[PLANNED] `repo-security-advisories-summary-summary-01`** — published security advisory metadata (normalized summary variant)
231. **[PLANNED] `repo-dependabot-alerts-summary-summary-01`** — publicly available dependency alert summary (normalized summary variant)
232. **[PLANNED] `repo-code-of-conduct-summary-01`** — code of conduct file presence (normalized summary variant)
233. **[PLANNED] `repo-contributing-guide-summary-01`** — contributing guide presence (normalized summary variant)
234. **[PLANNED] `repo-support-guide-summary-01`** — support guide presence (normalized summary variant)
235. **[PLANNED] `repo-funding-config-summary-01`** — funding configuration presence (normalized summary variant)
236. **[PLANNED] `repo-issue-template-list-summary-01`** — issue template file inventory (normalized summary variant)
237. **[PLANNED] `repo-pull-template-summary-01`** — pull request template presence (normalized summary variant)
238. **[PLANNED] `repo-editorconfig-summary-01`** — EditorConfig presence (normalized summary variant)
239. **[PLANNED] `repo-git-attributes-summary-01`** — gitattributes presence (normalized summary variant)
240. **[PLANNED] `repo-gitignore-summary-01`** — gitignore presence (normalized summary variant)
241. **[PLANNED] `repo-license-file-path-summary-01`** — license file path metadata (normalized summary variant)
242. **[PLANNED] `repo-readme-file-path-summary-01`** — README path metadata (normalized summary variant)
243. **[PLANNED] `repo-default-branch-protection-summary-01`** — public branch protection metadata when available (normalized summary variant)
244. **[PLANNED] `repo-community-profile-summary-01`** — community profile health metadata (normalized summary variant)
245. **[PLANNED] `repo-compare-summary-summary-01`** — public branch comparison summary (normalized summary variant)
246. **[PLANNED] `repo-fork-network-summary-summary-01`** — aggregate fork network metadata (normalized summary variant)
247. **[PLANNED] `repo-archive-download-metadata-summary-01`** — source archive metadata (normalized summary variant)
248. **[PLANNED] `repo-contents-root-list-summary-01`** — root directory names only (normalized summary variant)
249. **[PLANNED] `repo-contents-docs-list-summary-01`** — documentation directory names only (normalized summary variant)
250. **[PLANNED] `repo-contents-config-list-summary-01`** — public configuration filenames only (normalized summary variant)
251. **[PLANNED] `repo-citation-file-summary-01`** — CITATION file presence (normalized summary variant)
252. **[PLANNED] `repo-security-md-summary-01`** — SECURITY file presence (normalized summary variant)
253. **[PLANNED] `repo-funding-yml-summary-01`** — FUNDING file presence (normalized summary variant)
254. **[PLANNED] `repo-codeowners-presence-summary-01`** — CODEOWNERS file presence (normalized summary variant)
255. **[PLANNED] `repo-dependabot-config-summary-01`** — Dependabot config presence (normalized summary variant)
256. **[PLANNED] `repo-renovate-config-summary-01`** — Renovate config presence (normalized summary variant)
257. **[PLANNED] `repo-devcontainer-config-summary-01`** — devcontainer config presence (normalized summary variant)
258. **[PLANNED] `repo-codespaces-config-summary-01`** — Codespaces config presence (normalized summary variant)
259. **[PLANNED] `repo-pages-build-type-summary-01`** — Pages build metadata (normalized summary variant)
260. **[PLANNED] `repo-template-status-summary-01`** — template repository flag (normalized summary variant)
261. **[PLANNED] `repo-visibility-status-summary-01`** — public visibility metadata (normalized summary variant)
262. **[PLANNED] `repo-created-date-summary-01`** — repository creation timestamp (normalized summary variant)
263. **[PLANNED] `repo-updated-date-summary-01`** — repository update timestamp (normalized summary variant)
264. **[PLANNED] `repo-pushed-date-summary-01`** — last push timestamp (normalized summary variant)
265. **[PLANNED] `repo-size-metadata-summary-01`** — repository size metadata (normalized summary variant)
266. **[PLANNED] `repo-default-branch-summary-01`** — default branch metadata (normalized summary variant)
267. **[PLANNED] `repo-open-issues-count-summary-01`** — open issue count (normalized summary variant)
268. **[PLANNED] `repo-fork-count-summary-01`** — fork count (normalized summary variant)
269. **[PLANNED] `repo-star-count-summary-01`** — star count (normalized summary variant)
270. **[PLANNED] `repo-watcher-count-summary-01`** — watcher count (normalized summary variant)
271. **[PLANNED] `repo-network-count-summary-01`** — network count (normalized summary variant)
272. **[PLANNED] `repo-license-spdx-summary-01`** — SPDX license identifier (normalized summary variant)
273. **[PLANNED] `repo-language-primary-summary-01`** — primary language metadata (normalized summary variant)
274. **[PLANNED] `repo-topics-list-summary-01`** — repository topics list (normalized summary variant)
275. **[PLANNED] `repo-release-latest-summary-01`** — latest public release metadata (normalized summary variant)
276. **[PLANNED] `repo-tag-latest-summary-01`** — latest public tag metadata (normalized summary variant)
277. **[PLANNED] `repo-branch-names-summary-01`** — public branch names (normalized summary variant)
278. **[PLANNED] `repo-milestone-counts-summary-01`** — milestone counts (normalized summary variant)
279. **[PLANNED] `repo-discussion-categories-summary-01`** — public discussion category metadata (normalized summary variant)
280. **[PLANNED] `repo-action-workflow-files-summary-01`** — workflow filenames only (normalized summary variant)
281. **[PLANNED] `repo-public-pages-url-summary-01`** — public Pages URL metadata (normalized summary variant)
282. **[PLANNED] `repo-archive-state-summary-01`** — archived state flag (normalized summary variant)
283. **[PLANNED] `repo-fork-state-summary-01`** — fork state flag (normalized summary variant)
284. **[PLANNED] `repo-issue-feature-state-summary-01`** — issues feature flag (normalized summary variant)
285. **[PLANNED] `repo-wiki-feature-state-summary-01`** — wiki feature flag (normalized summary variant)
286. **[PLANNED] `repo-discussion-feature-state-summary-01`** — discussions feature flag (normalized summary variant)
287. **[PLANNED] `repo-projects-feature-state-summary-01`** — projects feature flag (normalized summary variant)
288. **[PLANNED] `repo-security-feature-state-summary-01`** — security feature flag (normalized summary variant)
289. **[PLANNED] `repo-squash-merge-setting-summary-01`** — merge method setting metadata (normalized summary variant)
290. **[PLANNED] `repo-merge-commit-setting-summary-01`** — merge method setting metadata (normalized summary variant)
291. **[PLANNED] `repo-rebase-merge-setting-summary-01`** — merge method setting metadata (normalized summary variant)
292. **[PLANNED] `repo-delete-branch-setting-summary-01`** — branch cleanup setting metadata (normalized summary variant)
293. **[PLANNED] `repo-allow-forking-setting-summary-01`** — fork setting metadata (normalized summary variant)
294. **[PLANNED] `repo-web-commit-signoff-setting-summary-01`** — commit signoff setting metadata (normalized summary variant)
295. **[PLANNED] `repo-license-file-metadata-summary-01`** — license file metadata (normalized summary variant)
296. **[PLANNED] `repo-readme-size-metadata-summary-01`** — README size metadata (normalized summary variant)
297. **[PLANNED] `repo-source-languages-summary-01`** — language byte-count summary (normalized summary variant)
298. **[PLANNED] `repo-release-prerelease-count-summary-01`** — prerelease count summary (normalized summary variant)
299. **[PLANNED] `repo-release-draft-count-summary-01`** — draft release count summary (normalized summary variant)
300. **[PLANNED] `repo-tag-count-summary-01`** — tag count summary (normalized summary variant)

## Domain & DNS Intelligence

1. **[READY] `dns-records`** — Resolve public DNS A/AAAA addresses
2. **[READY] `domain-rdap`** — Retrieve public domain registration events and nameserver metadata.
3. **[READY] `dns-over-https`** — Query public A, AAAA, MX, NS, TXT and CAA DNS records.
4. **[READY] `dns-mx`** — Resolve MX records
5. **[READY] `dns-ns`** — Resolve NS records
6. **[READY] `dns-txt`** — Resolve TXT records
7. **[READY] `dns-caa`** — Resolve CAA records
8. **[READY] `dns-cname`** — Resolve CNAME records
9. **[READY] `dns-soa`** — Resolve SOA records
10. **[PLANNED] `dns-a`** — a DNS record lookup
11. **[PLANNED] `dns-aaaa`** — aaaa DNS record lookup
12. **[PLANNED] `dns-mx-extended`** — mx DNS record lookup
13. **[PLANNED] `dns-ns-extended`** — ns DNS record lookup
14. **[PLANNED] `dns-txt-extended`** — txt DNS record lookup
15. **[PLANNED] `dns-caa-extended`** — caa DNS record lookup
16. **[PLANNED] `dns-cname-extended`** — cname DNS record lookup
17. **[PLANNED] `dns-soa-extended`** — soa DNS record lookup
18. **[PLANNED] `dns-ptr`** — ptr DNS record lookup
19. **[PLANNED] `dns-srv`** — srv DNS record lookup
20. **[PLANNED] `dns-https`** — https DNS record lookup
21. **[PLANNED] `dns-tlsa`** — tlsa DNS record lookup
22. **[PLANNED] `dns-naptr`** — naptr DNS record lookup
23. **[PLANNED] `dns-ds`** — ds DNS record lookup
24. **[PLANNED] `dns-dnskey`** — dnskey DNS record lookup
25. **[PLANNED] `dns-sshfp`** — sshfp DNS record lookup
26. **[PLANNED] `dns-rp`** — rp DNS record lookup
27. **[PLANNED] `dns-loc`** — loc DNS record lookup
28. **[PLANNED] `dns-hinfo`** — hinfo DNS record lookup
29. **[PLANNED] `dns-cert`** — cert DNS record lookup
30. **[PLANNED] `dns-svcb`** — svcb DNS record lookup
31. **[PLANNED] `dns-any`** — any DNS record lookup
32. **[PLANNED] `dns-mx-priority`** — mx priority DNS record lookup
33. **[PLANNED] `dns-ns-hostname`** — ns hostname DNS record lookup
34. **[PLANNED] `dns-txt-spf`** — txt spf DNS record lookup
35. **[PLANNED] `dns-txt-dmarc`** — txt dmarc DNS record lookup
36. **[PLANNED] `dns-txt-bimi`** — txt bimi DNS record lookup
37. **[PLANNED] `dns-txt-google-site-verification`** — txt google site verification DNS record lookup
38. **[PLANNED] `dns-txt-ms-domain-verification`** — txt ms domain verification DNS record lookup
39. **[PLANNED] `dns-txt-domainkey`** — txt domainkey DNS record lookup
40. **[PLANNED] `dns-txt-acme-challenge`** — txt acme challenge DNS record lookup
41. **[PLANNED] `dns-txt-atproto`** — txt atproto DNS record lookup
42. **[PLANNED] `dns-txt-github-domain-verification`** — txt github domain verification DNS record lookup
43. **[PLANNED] `dns-txt-facebook-domain-verification`** — txt facebook domain verification DNS record lookup
44. **[PLANNED] `dns-txt-apple-domain-verification`** — txt apple domain verification DNS record lookup
45. **[PLANNED] `dns-txt-mailchimp-verification`** — txt mailchimp verification DNS record lookup
46. **[PLANNED] `dns-txt-slack-domain-verification`** — txt slack domain verification DNS record lookup
47. **[PLANNED] `dns-txt-notion-verification`** — txt notion verification DNS record lookup
48. **[PLANNED] `dns-txt-shopify-verification`** — txt shopify verification DNS record lookup
49. **[PLANNED] `dns-txt-zoom-verification`** — txt zoom verification DNS record lookup
50. **[PLANNED] `dns-txt-dropbox-verification`** — txt dropbox verification DNS record lookup
51. **[PLANNED] `dns-txt-atlassian-verification`** — txt atlassian verification DNS record lookup
52. **[PLANNED] `dns-txt-salesforce-verification`** — txt salesforce verification DNS record lookup
53. **[PLANNED] `dns-txt-hubspot-verification`** — txt hubspot verification DNS record lookup
54. **[PLANNED] `dns-txt-sendgrid-verification`** — txt sendgrid verification DNS record lookup
55. **[PLANNED] `dns-txt-mailgun-verification`** — txt mailgun verification DNS record lookup
56. **[PLANNED] `dns-txt-postmark-verification`** — txt postmark verification DNS record lookup
57. **[PLANNED] `dns-txt-fastmail-verification`** — txt fastmail verification DNS record lookup
58. **[PLANNED] `dns-txt-protonmail-verification`** — txt protonmail verification DNS record lookup
59. **[PLANNED] `dns-txt-yandex-verification`** — txt yandex verification DNS record lookup
60. **[PLANNED] `dns-txt-amazon-ses-verification`** — txt amazon ses verification DNS record lookup
61. **[PLANNED] `dns-txt-cloudflare-verification`** — txt cloudflare verification DNS record lookup
62. **[PLANNED] `dns-txt-vercel-verification`** — txt vercel verification DNS record lookup
63. **[PLANNED] `dns-txt-netlify-verification`** — txt netlify verification DNS record lookup
64. **[PLANNED] `dns-txt-heroku-verification`** — txt heroku verification DNS record lookup
65. **[PLANNED] `dns-txt-digitalocean-verification`** — txt digitalocean verification DNS record lookup
66. **[PLANNED] `dns-txt-azure-verification`** — txt azure verification DNS record lookup
67. **[PLANNED] `dns-txt-google-cloud-verification`** — txt google cloud verification DNS record lookup
68. **[PLANNED] `dns-txt-aws-verification`** — txt aws verification DNS record lookup
69. **[PLANNED] `dns-txt-zoho-verification`** — txt zoho verification DNS record lookup
70. **[PLANNED] `dns-txt-wordpress-verification`** — txt wordpress verification DNS record lookup
71. **[PLANNED] `dns-txt-wix-verification`** — txt wix verification DNS record lookup
72. **[PLANNED] `dns-txt-squarespace-verification`** — txt squarespace verification DNS record lookup
73. **[PLANNED] `dns-txt-webflow-verification`** — txt webflow verification DNS record lookup
74. **[PLANNED] `dns-txt-gitlab-verification`** — txt gitlab verification DNS record lookup
75. **[PLANNED] `dns-txt-bitbucket-verification`** — txt bitbucket verification DNS record lookup
76. **[PLANNED] `dns-txt-pinterest-verification`** — txt pinterest verification DNS record lookup
77. **[PLANNED] `dns-txt-tiktok-verification`** — txt tiktok verification DNS record lookup
78. **[PLANNED] `dns-txt-linkedin-verification`** — txt linkedin verification DNS record lookup
79. **[PLANNED] `dns-txt-x-verification`** — txt x verification DNS record lookup
80. **[PLANNED] `dns-txt-mastodon-verification`** — txt mastodon verification DNS record lookup
81. **[PLANNED] `dns-txt-matrix-verification`** — txt matrix verification DNS record lookup
82. **[PLANNED] `dns-txt-element-verification`** — txt element verification DNS record lookup
83. **[PLANNED] `dns-txt-discord-verification`** — txt discord verification DNS record lookup
84. **[PLANNED] `dns-txt-telegram-verification`** — txt telegram verification DNS record lookup
85. **[PLANNED] `dns-txt-whatsapp-verification`** — txt whatsapp verification DNS record lookup
86. **[PLANNED] `dns-txt-reddit-verification`** — txt reddit verification DNS record lookup
87. **[PLANNED] `dns-txt-medium-verification`** — txt medium verification DNS record lookup
88. **[PLANNED] `dns-txt-substack-verification`** — txt substack verification DNS record lookup
89. **[PLANNED] `dns-txt-canonical-verification`** — txt canonical verification DNS record lookup
90. **[PLANNED] `dns-txt-spotify-verification`** — txt spotify verification DNS record lookup
91. **[PLANNED] `dns-txt-apple-music-verification`** — txt apple music verification DNS record lookup
92. **[PLANNED] `dns-txt-youtube-verification`** — txt youtube verification DNS record lookup
93. **[PLANNED] `dns-txt-twitch-verification`** — txt twitch verification DNS record lookup
94. **[PLANNED] `dns-txt-steam-verification`** — txt steam verification DNS record lookup
95. **[PLANNED] `dns-txt-epic-verification`** — txt epic verification DNS record lookup
96. **[PLANNED] `dns-txt-unity-verification`** — txt unity verification DNS record lookup
97. **[PLANNED] `dns-txt-unreal-verification`** — txt unreal verification DNS record lookup
98. **[PLANNED] `dns-txt-npm-verification`** — txt npm verification DNS record lookup
99. **[PLANNED] `dns-txt-pypi-verification`** — txt pypi verification DNS record lookup
100. **[PLANNED] `dns-txt-rubygems-verification`** — txt rubygems verification DNS record lookup
101. **[PLANNED] `dns-txt-crates-verification`** — txt crates verification DNS record lookup
102. **[PLANNED] `dns-txt-docker-verification`** — txt docker verification DNS record lookup
103. **[PLANNED] `dns-txt-kubernetes-verification`** — txt kubernetes verification DNS record lookup
104. **[PLANNED] `dns-txt-openssf-verification`** — txt openssf verification DNS record lookup
105. **[PLANNED] `dns-txt-letsencrypt-verification`** — txt letsencrypt verification DNS record lookup
106. **[PLANNED] `dns-txt-ssl-verification`** — txt ssl verification DNS record lookup
107. **[PLANNED] `dns-txt-issuer-verification`** — txt issuer verification DNS record lookup
108. **[PLANNED] `dns-txt-dns-provider-verification`** — txt dns provider verification DNS record lookup
109. **[PLANNED] `dns-txt-registrar-verification`** — txt registrar verification DNS record lookup
110. **[PLANNED] `dns-txt-cdn-verification`** — txt cdn verification DNS record lookup
111. **[PLANNED] `dns-txt-email-provider-verification`** — txt email provider verification DNS record lookup
112. **[PLANNED] `dns-txt-status-page-verification`** — txt status page verification DNS record lookup
113. **[PLANNED] `dns-txt-monitoring-verification`** — txt monitoring verification DNS record lookup
114. **[PLANNED] `dns-txt-analytics-verification`** — txt analytics verification DNS record lookup
115. **[PLANNED] `dns-txt-advertising-verification`** — txt advertising verification DNS record lookup
116. **[PLANNED] `dns-txt-payment-verification`** — txt payment verification DNS record lookup
117. **[PLANNED] `dns-txt-customer-support-verification`** — txt customer support verification DNS record lookup
118. **[PLANNED] `dns-txt-identity-provider-verification`** — txt identity provider verification DNS record lookup
119. **[PLANNED] `dns-txt-sso-verification`** — txt sso verification DNS record lookup
120. **[PLANNED] `dns-txt-privacy-verification`** — txt privacy verification DNS record lookup
121. **[PLANNED] `dns-txt-cookie-consent-verification`** — txt cookie consent verification DNS record lookup
122. **[PLANNED] `dns-txt-accessibility-verification`** — txt accessibility verification DNS record lookup
123. **[PLANNED] `dns-txt-legal-verification`** — txt legal verification DNS record lookup
124. **[PLANNED] `dns-txt-brand-verification`** — txt brand verification DNS record lookup
125. **[PLANNED] `dns-txt-app-verification`** — txt app verification DNS record lookup
126. **[PLANNED] `dns-txt-api-verification`** — txt api verification DNS record lookup
127. **[PLANNED] `dns-txt-docs-verification`** — txt docs verification DNS record lookup
128. **[PLANNED] `dns-txt-community-verification`** — txt community verification DNS record lookup
129. **[PLANNED] `dns-txt-open-source-verification`** — txt open source verification DNS record lookup
130. **[PLANNED] `dns-txt-research-verification`** — txt research verification DNS record lookup

## Website & HTTP Intelligence

1. **[READY] `http-headers`** — Read HTTP response headers from a supplied website
2. **[READY] `robots-txt`** — Retrieve a website public robots.txt policy file.
3. **[READY] `security-txt`** — Find and retrieve a website public security.txt contact policy.
4. **[READY] `sitemap`** — Read public sitemap.xml URLs or sitemap-index metadata.
5. **[READY] `web-homepage-title`** — Extract public homepage title
6. **[READY] `web-meta-description`** — Extract public meta description
7. **[READY] `web-canonical-url`** — Read public canonical URL
8. **[READY] `web-language`** — Read declared HTML language
9. **[READY] `web-link-summary`** — Summarize public same-site links
10. **[READY] `web-redirect-chain`** — Read normal website redirect destination
11. **[READY] `web-status`** — Read public HTTP status and content type
12. **[READY] `web-compression`** — Inspect public HTTP compression support
13. **[READY] `web-cache-headers`** — Inspect public cache-related headers
14. **[READY] `web-cors-headers`** — Read public CORS response headers
15. **[READY] `web-hsts`** — Inspect HTTP Strict Transport Security header
16. **[READY] `web-csp`** — Inspect Content-Security-Policy header
17. **[READY] `web-referrer-policy`** — Inspect Referrer-Policy header
18. **[READY] `web-permissions-policy`** — Inspect Permissions-Policy header
19. **[READY] `web-x-frame-options`** — Inspect X-Frame-Options header
20. **[READY] `web-x-content-type-options`** — Inspect X-Content-Type-Options header
21. **[READY] `web-cookie-flags`** — Summarize cookie security attributes without values
22. **[READY] `web-well-known-change-password`** — Check public change-password well-known route
23. **[READY] `web-well-known-host-meta`** — Read public host-meta document
24. **[READY] `web-well-known-webfinger`** — Check public WebFinger endpoint availability
25. **[READY] `web-feed-discovery`** — Discover public RSS/Atom feed links
26. **[READY] `web-manifest`** — Read public web app manifest metadata
27. **[READY] `web-favicon`** — Check public favicon metadata
28. **[READY] `web-opengraph`** — Extract public Open Graph metadata
29. **[READY] `web-twitter-cards`** — Extract public social-card metadata
30. **[READY] `web-sitemap-index`** — Inspect sitemap index metadata
31. **[PLANNED] `web-title`** — title public website metadata inspection
32. **[PLANNED] `web-description`** — description public website metadata inspection
33. **[PLANNED] `web-keywords`** — keywords public website metadata inspection
34. **[PLANNED] `web-canonical`** — canonical public website metadata inspection
35. **[PLANNED] `web-language-extended`** — language public website metadata inspection
36. **[PLANNED] `web-charset`** — charset public website metadata inspection
37. **[PLANNED] `web-viewport`** — viewport public website metadata inspection
38. **[PLANNED] `web-robots-meta`** — robots meta public website metadata inspection
39. **[PLANNED] `web-generator`** — generator public website metadata inspection
40. **[PLANNED] `web-theme-color`** — theme color public website metadata inspection
41. **[PLANNED] `web-author-meta`** — author meta public website metadata inspection
42. **[PLANNED] `web-publisher-meta`** — publisher meta public website metadata inspection
43. **[PLANNED] `web-application-name`** — application name public website metadata inspection
44. **[PLANNED] `web-referrer-meta`** — referrer meta public website metadata inspection
45. **[PLANNED] `web-color-scheme`** — color scheme public website metadata inspection
46. **[PLANNED] `web-og-title`** — og title public website metadata inspection
47. **[PLANNED] `web-og-description`** — og description public website metadata inspection
48. **[PLANNED] `web-og-image`** — og image public website metadata inspection
49. **[PLANNED] `web-og-url`** — og url public website metadata inspection
50. **[PLANNED] `web-og-type`** — og type public website metadata inspection
51. **[PLANNED] `web-og-site-name`** — og site name public website metadata inspection
52. **[PLANNED] `web-og-locale`** — og locale public website metadata inspection
53. **[PLANNED] `web-twitter-card`** — twitter card public website metadata inspection
54. **[PLANNED] `web-twitter-title`** — twitter title public website metadata inspection
55. **[PLANNED] `web-twitter-description`** — twitter description public website metadata inspection
56. **[PLANNED] `web-twitter-image`** — twitter image public website metadata inspection
57. **[PLANNED] `web-twitter-site`** — twitter site public website metadata inspection
58. **[PLANNED] `web-twitter-creator`** — twitter creator public website metadata inspection
59. **[PLANNED] `web-favicon-extended`** — favicon public website metadata inspection
60. **[PLANNED] `web-manifest-extended`** — manifest public website metadata inspection
61. **[PLANNED] `web-feed`** — feed public website metadata inspection
62. **[PLANNED] `web-rss`** — rss public website metadata inspection
63. **[PLANNED] `web-atom`** — atom public website metadata inspection
64. **[PLANNED] `web-sitemap`** — sitemap public website metadata inspection
65. **[PLANNED] `web-robots-txt`** — robots txt public website metadata inspection
66. **[PLANNED] `web-security-txt`** — security txt public website metadata inspection
67. **[PLANNED] `web-humans-txt`** — humans txt public website metadata inspection
68. **[PLANNED] `web-ads-txt`** — ads txt public website metadata inspection
69. **[PLANNED] `web-app-ads-txt`** — app ads txt public website metadata inspection
70. **[PLANNED] `web-security-contact`** — security contact public website metadata inspection
71. **[PLANNED] `web-well-known-links`** — well known links public website metadata inspection
72. **[PLANNED] `web-openid-config`** — openid config public website metadata inspection
73. **[PLANNED] `web-webfinger`** — webfinger public website metadata inspection
74. **[PLANNED] `web-host-meta`** — host meta public website metadata inspection
75. **[PLANNED] `web-change-password`** — change password public website metadata inspection
76. **[PLANNED] `web-assetlinks`** — assetlinks public website metadata inspection
77. **[PLANNED] `web-apple-association`** — apple association public website metadata inspection
78. **[PLANNED] `web-mta-sts`** — mta sts public website metadata inspection
79. **[PLANNED] `web-dnt-policy`** — dnt policy public website metadata inspection
80. **[PLANNED] `web-status-code`** — status code public website metadata inspection
81. **[PLANNED] `web-content-type`** — content type public website metadata inspection
82. **[PLANNED] `web-content-length`** — content length public website metadata inspection
83. **[PLANNED] `web-content-encoding`** — content encoding public website metadata inspection
84. **[PLANNED] `web-server-header`** — server header public website metadata inspection
85. **[PLANNED] `web-date-header`** — date header public website metadata inspection
86. **[PLANNED] `web-etag`** — etag public website metadata inspection
87. **[PLANNED] `web-last-modified`** — last modified public website metadata inspection
88. **[PLANNED] `web-cache-control`** — cache control public website metadata inspection
89. **[PLANNED] `web-expires`** — expires public website metadata inspection
90. **[PLANNED] `web-vary`** — vary public website metadata inspection
91. **[PLANNED] `web-accept-ranges`** — accept ranges public website metadata inspection
92. **[PLANNED] `web-hsts-extended`** — hsts public website metadata inspection
93. **[PLANNED] `web-csp-extended`** — csp public website metadata inspection
94. **[PLANNED] `web-csp-report-only`** — csp report only public website metadata inspection
95. **[PLANNED] `web-x-frame-options-extended`** — x frame options public website metadata inspection
96. **[PLANNED] `web-x-content-type-options-extended`** — x content type options public website metadata inspection
97. **[PLANNED] `web-referrer-policy-extended`** — referrer policy public website metadata inspection
98. **[PLANNED] `web-permissions-policy-extended`** — permissions policy public website metadata inspection
99. **[PLANNED] `web-cross-origin-opener`** — cross origin opener public website metadata inspection
100. **[PLANNED] `web-cross-origin-resource`** — cross origin resource public website metadata inspection
101. **[PLANNED] `web-cross-origin-embedder`** — cross origin embedder public website metadata inspection
102. **[PLANNED] `web-cross-origin-isolation`** — cross origin isolation public website metadata inspection
103. **[PLANNED] `web-cors`** — cors public website metadata inspection
104. **[PLANNED] `web-cors-methods`** — cors methods public website metadata inspection
105. **[PLANNED] `web-cors-headers-extended`** — cors headers public website metadata inspection
106. **[PLANNED] `web-cors-origin`** — cors origin public website metadata inspection
107. **[PLANNED] `web-cookie-flags-extended`** — cookie flags public website metadata inspection
108. **[PLANNED] `web-cookie-count`** — cookie count public website metadata inspection
109. **[PLANNED] `web-redirect-target`** — redirect target public website metadata inspection
110. **[PLANNED] `web-redirect-status`** — redirect status public website metadata inspection
111. **[PLANNED] `web-redirect-scheme`** — redirect scheme public website metadata inspection
112. **[PLANNED] `web-redirect-host`** — redirect host public website metadata inspection
113. **[PLANNED] `web-https-availability`** — https availability public website metadata inspection
114. **[PLANNED] `web-http-https-consistency`** — http https consistency public website metadata inspection
115. **[PLANNED] `web-www-apex-consistency`** — www apex consistency public website metadata inspection
116. **[PLANNED] `web-trailing-slash-consistency`** — trailing slash consistency public website metadata inspection
117. **[PLANNED] `web-compression-support`** — compression support public website metadata inspection
118. **[PLANNED] `web-brotli-support`** — brotli support public website metadata inspection
119. **[PLANNED] `web-gzip-support`** — gzip support public website metadata inspection
120. **[PLANNED] `web-http2-advertisement`** — http2 advertisement public website metadata inspection
121. **[PLANNED] `web-http3-advertisement`** — http3 advertisement public website metadata inspection
122. **[PLANNED] `web-alt-svc`** — alt svc public website metadata inspection
123. **[PLANNED] `web-link-header`** — link header public website metadata inspection
124. **[PLANNED] `web-preload-hints`** — preload hints public website metadata inspection
125. **[PLANNED] `web-dns-prefetch-hints`** — dns prefetch hints public website metadata inspection
126. **[PLANNED] `web-preconnect-hints`** — preconnect hints public website metadata inspection
127. **[PLANNED] `web-resource-hints`** — resource hints public website metadata inspection
128. **[PLANNED] `web-html-size`** — html size public website metadata inspection
129. **[PLANNED] `web-html-language`** — html language public website metadata inspection
130. **[PLANNED] `web-html-doctype`** — html doctype public website metadata inspection

## TLS & Certificate Transparency

1. **[READY] `tls-certificate`** — Inspect the public TLS certificate presented by a hostname.
2. **[READY] `tls-protocol-info`** — Read negotiated TLS protocol metadata
3. **[READY] `tls-cipher-info`** — Read negotiated TLS cipher metadata
4. **[READY] `tls-san-list`** — Read certificate subject alternative names
5. **[READY] `tls-issuer`** — Read public TLS certificate issuer
6. **[READY] `tls-validity`** — Read public TLS certificate validity dates
7. **[READY] `tls-subject`** — Read public TLS certificate subject
8. **[READY] `tls-expiry-days`** — Calculate days until public TLS certificate expiry
9. **[PLANNED] `cert-protocol`** — protocol public TLS certificate metadata
10. **[PLANNED] `cert-cipher`** — cipher public TLS certificate metadata
11. **[PLANNED] `cert-subject`** — subject public TLS certificate metadata
12. **[PLANNED] `cert-issuer`** — issuer public TLS certificate metadata
13. **[PLANNED] `cert-san`** — san public TLS certificate metadata
14. **[PLANNED] `cert-not-before`** — not before public TLS certificate metadata
15. **[PLANNED] `cert-not-after`** — not after public TLS certificate metadata
16. **[PLANNED] `cert-expiry-days`** — expiry days public TLS certificate metadata
17. **[PLANNED] `cert-serial`** — serial public TLS certificate metadata
18. **[PLANNED] `cert-signature-algorithm`** — signature algorithm public TLS certificate metadata
19. **[PLANNED] `cert-public-key-algorithm`** — public key algorithm public TLS certificate metadata
20. **[PLANNED] `cert-public-key-size`** — public key size public TLS certificate metadata
21. **[PLANNED] `cert-fingerprint-sha1`** — fingerprint sha1 public TLS certificate metadata
22. **[PLANNED] `cert-fingerprint-sha256`** — fingerprint sha256 public TLS certificate metadata
23. **[PLANNED] `cert-self-issued-flag`** — self issued flag public TLS certificate metadata
24. **[PLANNED] `cert-chain-length`** — chain length public TLS certificate metadata
25. **[PLANNED] `cert-chain-subjects`** — chain subjects public TLS certificate metadata
26. **[PLANNED] `cert-chain-issuers`** — chain issuers public TLS certificate metadata
27. **[PLANNED] `cert-hostname-match`** — hostname match public TLS certificate metadata
28. **[PLANNED] `cert-wildcard-san-count`** — wildcard san count public TLS certificate metadata
29. **[PLANNED] `cert-dns-san-count`** — dns san count public TLS certificate metadata
30. **[PLANNED] `cert-ip-san-count`** — ip san count public TLS certificate metadata
31. **[PLANNED] `cert-email-san-count`** — email san count public TLS certificate metadata
32. **[PLANNED] `cert-policy-oids`** — policy oids public TLS certificate metadata
33. **[PLANNED] `cert-extended-key-usage`** — extended key usage public TLS certificate metadata
34. **[PLANNED] `cert-key-usage`** — key usage public TLS certificate metadata
35. **[PLANNED] `cert-basic-constraints`** — basic constraints public TLS certificate metadata
36. **[PLANNED] `cert-subject-country`** — subject country public TLS certificate metadata
37. **[PLANNED] `cert-subject-organization`** — subject organization public TLS certificate metadata
38. **[PLANNED] `cert-issuer-country`** — issuer country public TLS certificate metadata
39. **[PLANNED] `cert-issuer-organization`** — issuer organization public TLS certificate metadata
40. **[PLANNED] `cert-certificate-version`** — certificate version public TLS certificate metadata
41. **[PLANNED] `cert-ocsp-url`** — ocsp url public TLS certificate metadata
42. **[PLANNED] `cert-crl-url`** — crl url public TLS certificate metadata
43. **[PLANNED] `cert-ca-issuers-url`** — ca issuers url public TLS certificate metadata
44. **[PLANNED] `cert-aia-extension`** — aia extension public TLS certificate metadata
45. **[PLANNED] `cert-ocsp-stapling-hint`** — ocsp stapling hint public TLS certificate metadata
46. **[PLANNED] `cert-sct-extension`** — sct extension public TLS certificate metadata
47. **[PLANNED] `cert-ct-log-hints`** — ct log hints public TLS certificate metadata
48. **[PLANNED] `cert-certificate-transparency-links`** — certificate transparency links public TLS certificate metadata
49. **[PLANNED] `cert-tls-alpn`** — tls alpn public TLS certificate metadata
50. **[PLANNED] `cert-tls-session-resumption`** — tls session resumption public TLS certificate metadata
51. **[PLANNED] `cert-tls-compression`** — tls compression public TLS certificate metadata
52. **[PLANNED] `cert-tls-renegotiation`** — tls renegotiation public TLS certificate metadata
53. **[PLANNED] `cert-tls-early-data`** — tls early data public TLS certificate metadata
54. **[PLANNED] `cert-tls-curve`** — tls curve public TLS certificate metadata
55. **[PLANNED] `cert-tls-signature-scheme`** — tls signature scheme public TLS certificate metadata
56. **[PLANNED] `cert-tls-key-exchange`** — tls key exchange public TLS certificate metadata
57. **[PLANNED] `cert-tls-server-name`** — tls server name public TLS certificate metadata
58. **[PLANNED] `cert-tls-handshake-time`** — tls handshake time public TLS certificate metadata
59. **[PLANNED] `cert-tls-alert-summary`** — tls alert summary public TLS certificate metadata
60. **[PLANNED] `cert-tls-version-support`** — tls version support public TLS certificate metadata
61. **[PLANNED] `cert-tls-cipher-preference`** — tls cipher preference public TLS certificate metadata
62. **[PLANNED] `cert-tls-cert-match`** — tls cert match public TLS certificate metadata
63. **[PLANNED] `cert-tls-cert-expiry-window`** — tls cert expiry window public TLS certificate metadata
64. **[PLANNED] `cert-tls-cert-validity-window`** — tls cert validity window public TLS certificate metadata
65. **[PLANNED] `cert-tls-chain-completeness`** — tls chain completeness public TLS certificate metadata
66. **[PLANNED] `cert-tls-chain-order`** — tls chain order public TLS certificate metadata
67. **[PLANNED] `cert-tls-chain-root-hint`** — tls chain root hint public TLS certificate metadata
68. **[PLANNED] `cert-tls-leaf-ca-flag`** — tls leaf ca flag public TLS certificate metadata
69. **[PLANNED] `cert-tls-ca-name`** — tls ca name public TLS certificate metadata
70. **[PLANNED] `cert-tls-cert-policy-summary`** — tls cert policy summary public TLS certificate metadata
71. **[PLANNED] `cert-tls-cert-extension-summary`** — tls cert extension summary public TLS certificate metadata
72. **[PLANNED] `cert-tls-cert-subject-summary`** — tls cert subject summary public TLS certificate metadata
73. **[PLANNED] `cert-tls-cert-issuer-summary`** — tls cert issuer summary public TLS certificate metadata
74. **[PLANNED] `cert-tls-cert-san-summary`** — tls cert san summary public TLS certificate metadata
75. **[PLANNED] `cert-tls-cert-fingerprint-summary`** — tls cert fingerprint summary public TLS certificate metadata
76. **[PLANNED] `cert-tls-cert-key-summary`** — tls cert key summary public TLS certificate metadata
77. **[PLANNED] `cert-tls-cert-signature-summary`** — tls cert signature summary public TLS certificate metadata
78. **[PLANNED] `cert-tls-cert-validity-summary`** — tls cert validity summary public TLS certificate metadata
79. **[PLANNED] `cert-tls-cert-chain-summary`** — tls cert chain summary public TLS certificate metadata
80. **[PLANNED] `cert-tls-cert-transparency-summary`** — tls cert transparency summary public TLS certificate metadata
81. **[PLANNED] `cert-tls-cert-revocation-hints`** — tls cert revocation hints public TLS certificate metadata
82. **[PLANNED] `cert-tls-cert-name-coverage`** — tls cert name coverage public TLS certificate metadata
83. **[PLANNED] `cert-tls-cert-host-coverage`** — tls cert host coverage public TLS certificate metadata
84. **[PLANNED] `cert-tls-cert-ip-coverage`** — tls cert ip coverage public TLS certificate metadata
85. **[PLANNED] `cert-tls-cert-renewal-window`** — tls cert renewal window public TLS certificate metadata
86. **[PLANNED] `cert-tls-cert-days-remaining`** — tls cert days remaining public TLS certificate metadata
87. **[PLANNED] `cert-tls-cert-days-active`** — tls cert days active public TLS certificate metadata
88. **[PLANNED] `cert-tls-cert-date-format`** — tls cert date format public TLS certificate metadata
89. **[PLANNED] `cert-tls-cert-serial-format`** — tls cert serial format public TLS certificate metadata
90. **[PLANNED] `cert-tls-cert-subject-alt-count`** — tls cert subject alt count public TLS certificate metadata
91. **[PLANNED] `cert-tls-cert-issuer-alt-count`** — tls cert issuer alt count public TLS certificate metadata
92. **[PLANNED] `cert-tls-cert-extension-count`** — tls cert extension count public TLS certificate metadata
93. **[PLANNED] `cert-tls-cert-policy-count`** — tls cert policy count public TLS certificate metadata
94. **[PLANNED] `cert-tls-cert-key-usage-count`** — tls cert key usage count public TLS certificate metadata
95. **[PLANNED] `cert-tls-cert-eku-count`** — tls cert eku count public TLS certificate metadata
96. **[PLANNED] `cert-tls-cert-chain-depth`** — tls cert chain depth public TLS certificate metadata
97. **[PLANNED] `cert-tls-cert-path-length`** — tls cert path length public TLS certificate metadata
98. **[PLANNED] `cert-tls-cert-ca-status`** — tls cert ca status public TLS certificate metadata
99. **[PLANNED] `cert-tls-cert-wildcard-status`** — tls cert wildcard status public TLS certificate metadata
100. **[PLANNED] `cert-tls-cert-self-signed-status`** — tls cert self signed status public TLS certificate metadata

## Network Metadata

1. **[READY] `ip-rdap`** — Read public IP registration metadata
2. **[READY] `ip-geolocation-coarse`** — Read coarse public IP geolocation metadata
3. **[READY] `ip-asn`** — Read public ASN and network owner metadata
4. **[READY] `ip-reverse-dns`** — Read public reverse-DNS names
5. **[READY] `ip-prefix-info`** — Read public network prefix metadata
6. **[READY] `ip-country-code`** — Read public IP country-code metadata
7. **[READY] `ip-timezone`** — Read public IP timezone metadata
8. **[PLANNED] `net-ip-rdap`** — ip rdap public network metadata lookup
9. **[PLANNED] `net-ip-asn`** — ip asn public network metadata lookup
10. **[PLANNED] `net-ip-prefix`** — ip prefix public network metadata lookup
11. **[PLANNED] `net-ip-country`** — ip country public network metadata lookup
12. **[PLANNED] `net-ip-region`** — ip region public network metadata lookup
13. **[PLANNED] `net-ip-city-coarse`** — ip city coarse public network metadata lookup
14. **[PLANNED] `net-ip-timezone`** — ip timezone public network metadata lookup
15. **[PLANNED] `net-ip-organization`** — ip organization public network metadata lookup
16. **[PLANNED] `net-ip-network-name`** — ip network name public network metadata lookup
17. **[PLANNED] `net-ip-registry`** — ip registry public network metadata lookup
18. **[PLANNED] `net-ip-allocation-date`** — ip allocation date public network metadata lookup
19. **[PLANNED] `net-ip-allocation-status`** — ip allocation status public network metadata lookup
20. **[PLANNED] `net-ip-prefix-length`** — ip prefix length public network metadata lookup
21. **[PLANNED] `net-ip-cidr`** — ip cidr public network metadata lookup
22. **[PLANNED] `net-ip-reverse-dns`** — ip reverse dns public network metadata lookup
23. **[PLANNED] `net-ip-forward-confirmation`** — ip forward confirmation public network metadata lookup
24. **[PLANNED] `net-ip-version`** — ip version public network metadata lookup
25. **[PLANNED] `net-ip-address-type`** — ip address type public network metadata lookup
26. **[PLANNED] `net-ip-global-routability`** — ip global routability public network metadata lookup
27. **[PLANNED] `net-ip-special-purpose`** — ip special purpose public network metadata lookup
28. **[PLANNED] `net-ip-geolocation-coarse`** — ip geolocation coarse public network metadata lookup
29. **[PLANNED] `net-ip-connection-type`** — ip connection type public network metadata lookup
30. **[PLANNED] `net-ip-isp-name`** — ip isp name public network metadata lookup
31. **[PLANNED] `net-ip-domain-hint`** — ip domain hint public network metadata lookup
32. **[PLANNED] `net-ip-hostname-hint`** — ip hostname hint public network metadata lookup
33. **[PLANNED] `net-ip-anycast-hint`** — ip anycast hint public network metadata lookup
34. **[PLANNED] `net-ip-abuse-contact-presence`** — ip abuse contact presence public network metadata lookup
35. **[PLANNED] `net-ip-rir-source`** — ip rir source public network metadata lookup
36. **[PLANNED] `net-ip-rdap-events`** — ip rdap events public network metadata lookup
37. **[PLANNED] `net-ip-rdap-links`** — ip rdap links public network metadata lookup
38. **[PLANNED] `net-ip-rdap-entities-summary`** — ip rdap entities summary public network metadata lookup
39. **[PLANNED] `net-ip-rdap-status`** — ip rdap status public network metadata lookup
40. **[PLANNED] `net-ip-rdap-notices`** — ip rdap notices public network metadata lookup
41. **[PLANNED] `net-ip-rdap-port43`** — ip rdap port43 public network metadata lookup
42. **[PLANNED] `net-ip-rdap-network-type`** — ip rdap network type public network metadata lookup
43. **[PLANNED] `net-ip-rdap-country`** — ip rdap country public network metadata lookup
44. **[PLANNED] `net-ip-rdap-name`** — ip rdap name public network metadata lookup
45. **[PLANNED] `net-ip-rdap-handle`** — ip rdap handle public network metadata lookup
46. **[PLANNED] `net-ip-rdap-start-address`** — ip rdap start address public network metadata lookup
47. **[PLANNED] `net-ip-rdap-end-address`** — ip rdap end address public network metadata lookup
48. **[PLANNED] `net-ip-rdap-parent-handle`** — ip rdap parent handle public network metadata lookup
49. **[PLANNED] `net-ip-rdap-cidr0`** — ip rdap cidr0 public network metadata lookup
50. **[PLANNED] `net-ip-rdap-registration-date`** — ip rdap registration date public network metadata lookup
51. **[PLANNED] `net-ip-rdap-last-changed`** — ip rdap last changed public network metadata lookup
52. **[PLANNED] `net-ip-rdap-expiry-date`** — ip rdap expiry date public network metadata lookup
53. **[PLANNED] `net-ip-rdap-last-update`** — ip rdap last update public network metadata lookup
54. **[PLANNED] `net-ip-rdap-object-class`** — ip rdap object class public network metadata lookup
55. **[PLANNED] `net-ip-rdap-remarks-summary`** — ip rdap remarks summary public network metadata lookup
56. **[PLANNED] `net-ip-rdap-public-links`** — ip rdap public links public network metadata lookup
57. **[PLANNED] `net-ip-asn-number`** — ip asn number public network metadata lookup
58. **[PLANNED] `net-ip-asn-name`** — ip asn name public network metadata lookup
59. **[PLANNED] `net-ip-asn-country`** — ip asn country public network metadata lookup
60. **[PLANNED] `net-ip-asn-prefix-count`** — ip asn prefix count public network metadata lookup
61. **[PLANNED] `net-ip-asn-rir`** — ip asn rir public network metadata lookup
62. **[PLANNED] `net-ip-asn-registry-date`** — ip asn registry date public network metadata lookup
63. **[PLANNED] `net-ip-asn-last-change`** — ip asn last change public network metadata lookup
64. **[PLANNED] `net-ip-asn-route-origin`** — ip asn route origin public network metadata lookup
65. **[PLANNED] `net-ip-asn-organization`** — ip asn organization public network metadata lookup
66. **[PLANNED] `net-ip-asn-description`** — ip asn description public network metadata lookup
67. **[PLANNED] `net-ip-asn-status`** — ip asn status public network metadata lookup
68. **[PLANNED] `net-ip-asn-public-links`** — ip asn public links public network metadata lookup
69. **[PLANNED] `net-ip-network-summary`** — ip network summary public network metadata lookup
70. **[PLANNED] `net-ip-network-location-hint`** — ip network location hint public network metadata lookup
71. **[PLANNED] `net-ip-network-registration-hint`** — ip network registration hint public network metadata lookup
72. **[PLANNED] `net-ip-network-status-hint`** — ip network status hint public network metadata lookup
73. **[PLANNED] `net-ip-network-owner-type`** — ip network owner type public network metadata lookup
74. **[PLANNED] `net-ip-network-parent-summary`** — ip network parent summary public network metadata lookup
75. **[PLANNED] `net-ip-network-range-summary`** — ip network range summary public network metadata lookup
76. **[PLANNED] `net-ip-network-cidr-summary`** — ip network cidr summary public network metadata lookup
77. **[PLANNED] `net-ip-network-routing-hint`** — ip network routing hint public network metadata lookup
78. **[PLANNED] `net-ip-network-geofeed-hint`** — ip network geofeed hint public network metadata lookup
79. **[PLANNED] `net-ip-network-contact-presence`** — ip network contact presence public network metadata lookup
80. **[PLANNED] `net-ip-network-abuse-role-presence`** — ip network abuse role presence public network metadata lookup

## Public Code Search

1. **[PLANNED] `code-repository-name`** — repository name search in public source-code metadata
2. **[PLANNED] `code-repository-description`** — repository description search in public source-code metadata
3. **[PLANNED] `code-repository-topic`** — repository topic search in public source-code metadata
4. **[PLANNED] `code-repository-language`** — repository language search in public source-code metadata
5. **[PLANNED] `code-repository-license`** — repository license search in public source-code metadata
6. **[PLANNED] `code-repository-readme-term`** — repository readme term search in public source-code metadata
7. **[PLANNED] `code-repository-file-name`** — repository file name search in public source-code metadata
8. **[PLANNED] `code-repository-path-name`** — repository path name search in public source-code metadata
9. **[PLANNED] `code-repository-extension`** — repository extension search in public source-code metadata
10. **[PLANNED] `code-repository-manifest-name`** — repository manifest name search in public source-code metadata
11. **[PLANNED] `code-repository-config-name`** — repository config name search in public source-code metadata
12. **[PLANNED] `code-repository-documentation-name`** — repository documentation name search in public source-code metadata
13. **[PLANNED] `code-repository-example-name`** — repository example name search in public source-code metadata
14. **[PLANNED] `code-repository-test-name`** — repository test name search in public source-code metadata
15. **[PLANNED] `code-repository-build-file`** — repository build file search in public source-code metadata
16. **[PLANNED] `code-repository-ci-file`** — repository ci file search in public source-code metadata
17. **[PLANNED] `code-repository-container-file`** — repository container file search in public source-code metadata
18. **[PLANNED] `code-repository-package-file`** — repository package file search in public source-code metadata
19. **[PLANNED] `code-repository-lockfile`** — repository lockfile search in public source-code metadata
20. **[PLANNED] `code-repository-api-spec`** — repository api spec search in public source-code metadata
21. **[PLANNED] `code-repository-openapi-file`** — repository openapi file search in public source-code metadata
22. **[PLANNED] `code-repository-graphql-schema`** — repository graphql schema search in public source-code metadata
23. **[PLANNED] `code-repository-proto-file`** — repository proto file search in public source-code metadata
24. **[PLANNED] `code-repository-sql-file`** — repository sql file search in public source-code metadata
25. **[PLANNED] `code-repository-migration-file`** — repository migration file search in public source-code metadata
26. **[PLANNED] `code-repository-dockerfile`** — repository dockerfile search in public source-code metadata
27. **[PLANNED] `code-repository-compose-file`** — repository compose file search in public source-code metadata
28. **[PLANNED] `code-repository-makefile`** — repository makefile search in public source-code metadata
29. **[PLANNED] `code-repository-cmake-file`** — repository cmake file search in public source-code metadata
30. **[PLANNED] `code-repository-workflow-file`** — repository workflow file search in public source-code metadata
31. **[PLANNED] `code-repository-editorconfig`** — repository editorconfig search in public source-code metadata
32. **[PLANNED] `code-repository-gitignore`** — repository gitignore search in public source-code metadata
33. **[PLANNED] `code-repository-license-file`** — repository license file search in public source-code metadata
34. **[PLANNED] `code-repository-security-file`** — repository security file search in public source-code metadata
35. **[PLANNED] `code-repository-codeowners-file`** — repository codeowners file search in public source-code metadata
36. **[PLANNED] `code-repository-contributing-file`** — repository contributing file search in public source-code metadata
37. **[PLANNED] `code-repository-citation-file`** — repository citation file search in public source-code metadata
38. **[PLANNED] `code-repository-funding-file`** — repository funding file search in public source-code metadata
39. **[PLANNED] `code-repository-changelog-file`** — repository changelog file search in public source-code metadata
40. **[PLANNED] `code-repository-roadmap-file`** — repository roadmap file search in public source-code metadata
41. **[PLANNED] `code-repository-architecture-file`** — repository architecture file search in public source-code metadata
42. **[PLANNED] `code-repository-benchmark-file`** — repository benchmark file search in public source-code metadata
43. **[PLANNED] `code-repository-performance-file`** — repository performance file search in public source-code metadata
44. **[PLANNED] `code-repository-accessibility-file`** — repository accessibility file search in public source-code metadata
45. **[PLANNED] `code-repository-localization-file`** — repository localization file search in public source-code metadata
46. **[PLANNED] `code-repository-translation-file`** — repository translation file search in public source-code metadata
47. **[PLANNED] `code-repository-theme-file`** — repository theme file search in public source-code metadata
48. **[PLANNED] `code-repository-plugin-file`** — repository plugin file search in public source-code metadata
49. **[PLANNED] `code-repository-extension-file`** — repository extension file search in public source-code metadata
50. **[PLANNED] `code-repository-template-file`** — repository template file search in public source-code metadata
51. **[PLANNED] `code-repository-sample-file`** — repository sample file search in public source-code metadata
52. **[PLANNED] `code-repository-tutorial-file`** — repository tutorial file search in public source-code metadata
53. **[PLANNED] `code-repository-notebook-file`** — repository notebook file search in public source-code metadata
54. **[PLANNED] `code-repository-dataset-metadata`** — repository dataset metadata search in public source-code metadata
55. **[PLANNED] `code-repository-schema-file`** — repository schema file search in public source-code metadata
56. **[PLANNED] `code-repository-types-file`** — repository types file search in public source-code metadata
57. **[PLANNED] `code-repository-interface-file`** — repository interface file search in public source-code metadata
58. **[PLANNED] `code-repository-header-file`** — repository header file search in public source-code metadata
59. **[PLANNED] `code-repository-source-file`** — repository source file search in public source-code metadata
60. **[PLANNED] `code-repository-script-file`** — repository script file search in public source-code metadata
61. **[PLANNED] `code-repository-static-asset`** — repository static asset search in public source-code metadata
62. **[PLANNED] `code-repository-font-asset`** — repository font asset search in public source-code metadata
63. **[PLANNED] `code-repository-image-asset`** — repository image asset search in public source-code metadata
64. **[PLANNED] `code-repository-svg-asset`** — repository svg asset search in public source-code metadata
65. **[PLANNED] `code-repository-webmanifest-file`** — repository webmanifest file search in public source-code metadata
66. **[PLANNED] `code-repository-feed-file`** — repository feed file search in public source-code metadata
67. **[PLANNED] `code-repository-sitemap-file`** — repository sitemap file search in public source-code metadata
68. **[PLANNED] `code-repository-robots-file`** — repository robots file search in public source-code metadata
69. **[PLANNED] `code-repository-license-spdx`** — repository license spdx search in public source-code metadata
70. **[PLANNED] `code-repository-language-stats`** — repository language stats search in public source-code metadata
71. **[PLANNED] `code-repository-topic-stats`** — repository topic stats search in public source-code metadata
72. **[PLANNED] `code-repository-file-tree-summary`** — repository file tree summary search in public source-code metadata
73. **[PLANNED] `code-repository-documentation-index`** — repository documentation index search in public source-code metadata
74. **[PLANNED] `code-repository-public-api-docs`** — repository public api docs search in public source-code metadata
75. **[PLANNED] `code-repository-package-metadata`** — repository package metadata search in public source-code metadata
76. **[PLANNED] `code-repository-dependency-manifest`** — repository dependency manifest search in public source-code metadata
77. **[PLANNED] `code-repository-build-system-hint`** — repository build system hint search in public source-code metadata
78. **[PLANNED] `code-repository-framework-hint`** — repository framework hint search in public source-code metadata
79. **[PLANNED] `code-repository-test-framework-hint`** — repository test framework hint search in public source-code metadata
80. **[PLANNED] `code-repository-ci-provider-hint`** — repository ci provider hint search in public source-code metadata

## Cloud & Public Asset Metadata

1. **[READY] `cloudflare-trace`** — Read public Cloudflare edge metadata when available
2. **[READY] `security-contact`** — Extract public security contact URL
3. **[READY] `well-known-openid-config`** — Read public OpenID configuration metadata
4. **[READY] `well-known-assetlinks`** — Read public Android asset links metadata
5. **[READY] `well-known-apple-app-site-association`** — Read public Apple app-site association metadata
6. **[READY] `well-known-dnt`** — Check public tracking-preference resource
7. **[READY] `well-known-mta-sts`** — Read public MTA-STS policy metadata
8. **[READY] `well-known-dmarc`** — Read public DMARC DNS policy
9. **[READY] `well-known-spf`** — Read public SPF DNS policy
10. **[READY] `well-known-bimi`** — Read public BIMI DNS metadata
11. **[PLANNED] `cloud-dns-provider-hint`** — dns provider hint public cloud/service configuration metadata
12. **[PLANNED] `cloud-cdn-provider-hint`** — cdn provider hint public cloud/service configuration metadata
13. **[PLANNED] `cloud-hosting-provider-hint`** — hosting provider hint public cloud/service configuration metadata
14. **[PLANNED] `cloud-email-provider-hint`** — email provider hint public cloud/service configuration metadata
15. **[PLANNED] `cloud-mx-provider-hint`** — mx provider hint public cloud/service configuration metadata
16. **[PLANNED] `cloud-nameserver-provider-hint`** — nameserver provider hint public cloud/service configuration metadata
17. **[PLANNED] `cloud-certificate-provider-hint`** — certificate provider hint public cloud/service configuration metadata
18. **[PLANNED] `cloud-object-storage-domain-hint`** — object storage domain hint public cloud/service configuration metadata
19. **[PLANNED] `cloud-static-site-hosting-hint`** — static site hosting hint public cloud/service configuration metadata
20. **[PLANNED] `cloud-pages-hosting-hint`** — pages hosting hint public cloud/service configuration metadata
21. **[PLANNED] `cloud-app-hosting-hint`** — app hosting hint public cloud/service configuration metadata
22. **[PLANNED] `cloud-api-hosting-hint`** — api hosting hint public cloud/service configuration metadata
23. **[PLANNED] `cloud-status-page-provider-hint`** — status page provider hint public cloud/service configuration metadata
24. **[PLANNED] `cloud-monitoring-provider-hint`** — monitoring provider hint public cloud/service configuration metadata
25. **[PLANNED] `cloud-analytics-provider-hint`** — analytics provider hint public cloud/service configuration metadata
26. **[PLANNED] `cloud-tag-manager-provider-hint`** — tag manager provider hint public cloud/service configuration metadata
27. **[PLANNED] `cloud-identity-provider-hint`** — identity provider hint public cloud/service configuration metadata
28. **[PLANNED] `cloud-sso-provider-hint`** — sso provider hint public cloud/service configuration metadata
29. **[PLANNED] `cloud-oauth-discovery-hint`** — oauth discovery hint public cloud/service configuration metadata
30. **[PLANNED] `cloud-openid-discovery-hint`** — openid discovery hint public cloud/service configuration metadata
31. **[PLANNED] `cloud-well-known-inventory`** — well known inventory public cloud/service configuration metadata
32. **[PLANNED] `cloud-assetlinks-inventory`** — assetlinks inventory public cloud/service configuration metadata
33. **[PLANNED] `cloud-apple-app-site-association`** — apple app site association public cloud/service configuration metadata
34. **[PLANNED] `cloud-mta-sts-policy`** — mta sts policy public cloud/service configuration metadata
35. **[PLANNED] `cloud-dmarc-policy`** — dmarc policy public cloud/service configuration metadata
36. **[PLANNED] `cloud-spf-policy`** — spf policy public cloud/service configuration metadata
37. **[PLANNED] `cloud-bimi-policy`** — bimi policy public cloud/service configuration metadata
38. **[PLANNED] `cloud-tls-reporting-policy`** — tls reporting policy public cloud/service configuration metadata
39. **[PLANNED] `cloud-security-contact-policy`** — security contact policy public cloud/service configuration metadata
40. **[PLANNED] `cloud-security-disclosure-policy`** — security disclosure policy public cloud/service configuration metadata
41. **[PLANNED] `cloud-security-policy-url`** — security policy url public cloud/service configuration metadata
42. **[PLANNED] `cloud-cloudflare-trace-metadata`** — cloudflare trace metadata public cloud/service configuration metadata
43. **[PLANNED] `cloud-cloudfront-header-hint`** — cloudfront header hint public cloud/service configuration metadata
44. **[PLANNED] `cloud-fastly-header-hint`** — fastly header hint public cloud/service configuration metadata
45. **[PLANNED] `cloud-akamai-header-hint`** — akamai header hint public cloud/service configuration metadata
46. **[PLANNED] `cloud-vercel-header-hint`** — vercel header hint public cloud/service configuration metadata
47. **[PLANNED] `cloud-netlify-header-hint`** — netlify header hint public cloud/service configuration metadata
48. **[PLANNED] `cloud-github-pages-hint`** — github pages hint public cloud/service configuration metadata
49. **[PLANNED] `cloud-gitlab-pages-hint`** — gitlab pages hint public cloud/service configuration metadata
50. **[PLANNED] `cloud-azure-web-app-hint`** — azure web app hint public cloud/service configuration metadata
51. **[PLANNED] `cloud-aws-cloudfront-hint`** — aws cloudfront hint public cloud/service configuration metadata
52. **[PLANNED] `cloud-aws-s3-website-hint`** — aws s3 website hint public cloud/service configuration metadata
53. **[PLANNED] `cloud-google-cloud-storage-hint`** — google cloud storage hint public cloud/service configuration metadata
54. **[PLANNED] `cloud-firebase-hosting-hint`** — firebase hosting hint public cloud/service configuration metadata
55. **[PLANNED] `cloud-heroku-hosting-hint`** — heroku hosting hint public cloud/service configuration metadata
56. **[PLANNED] `cloud-render-hosting-hint`** — render hosting hint public cloud/service configuration metadata
57. **[PLANNED] `cloud-fly-hosting-hint`** — fly hosting hint public cloud/service configuration metadata
58. **[PLANNED] `cloud-railway-hosting-hint`** — railway hosting hint public cloud/service configuration metadata
59. **[PLANNED] `cloud-digitalocean-app-hint`** — digitalocean app hint public cloud/service configuration metadata
60. **[PLANNED] `cloud-surge-hosting-hint`** — surge hosting hint public cloud/service configuration metadata
61. **[PLANNED] `cloud-wordpress-hosting-hint`** — wordpress hosting hint public cloud/service configuration metadata
62. **[PLANNED] `cloud-shopify-hosting-hint`** — shopify hosting hint public cloud/service configuration metadata
63. **[PLANNED] `cloud-wix-hosting-hint`** — wix hosting hint public cloud/service configuration metadata
64. **[PLANNED] `cloud-squarespace-hosting-hint`** — squarespace hosting hint public cloud/service configuration metadata
65. **[PLANNED] `cloud-webflow-hosting-hint`** — webflow hosting hint public cloud/service configuration metadata
66. **[PLANNED] `cloud-ghost-hosting-hint`** — ghost hosting hint public cloud/service configuration metadata
67. **[PLANNED] `cloud-pantheon-hosting-hint`** — pantheon hosting hint public cloud/service configuration metadata
68. **[PLANNED] `cloud-wpengine-hosting-hint`** — wpengine hosting hint public cloud/service configuration metadata
69. **[PLANNED] `cloud-cloudflare-pages-hint`** — cloudflare pages hint public cloud/service configuration metadata
70. **[PLANNED] `cloud-cloudflare-workers-hint`** — cloudflare workers hint public cloud/service configuration metadata
71. **[PLANNED] `cloud-cloudflare-r2-hint`** — cloudflare r2 hint public cloud/service configuration metadata
72. **[PLANNED] `cloud-azure-front-door-hint`** — azure front door hint public cloud/service configuration metadata
73. **[PLANNED] `cloud-azure-static-web-app-hint`** — azure static web app hint public cloud/service configuration metadata
74. **[PLANNED] `cloud-aws-amplify-hint`** — aws amplify hint public cloud/service configuration metadata
75. **[PLANNED] `cloud-aws-api-gateway-hint`** — aws api gateway hint public cloud/service configuration metadata
76. **[PLANNED] `cloud-aws-elb-hint`** — aws elb hint public cloud/service configuration metadata
77. **[PLANNED] `cloud-aws-alb-hint`** — aws alb hint public cloud/service configuration metadata
78. **[PLANNED] `cloud-gcp-run-hint`** — gcp run hint public cloud/service configuration metadata
79. **[PLANNED] `cloud-gcp-app-engine-hint`** — gcp app engine hint public cloud/service configuration metadata
80. **[PLANNED] `cloud-gcp-firebase-hint`** — gcp firebase hint public cloud/service configuration metadata
81. **[PLANNED] `cloud-gcp-load-balancer-hint`** — gcp load balancer hint public cloud/service configuration metadata
82. **[PLANNED] `cloud-kubernetes-ingress-hint`** — kubernetes ingress hint public cloud/service configuration metadata
83. **[PLANNED] `cloud-public-service-discovery-hint`** — public service discovery hint public cloud/service configuration metadata
84. **[PLANNED] `cloud-public-api-base-url-hint`** — public api base url hint public cloud/service configuration metadata
85. **[PLANNED] `cloud-public-docs-endpoint-hint`** — public docs endpoint hint public cloud/service configuration metadata
86. **[PLANNED] `cloud-public-status-endpoint-hint`** — public status endpoint hint public cloud/service configuration metadata
87. **[PLANNED] `cloud-public-health-endpoint-hint`** — public health endpoint hint public cloud/service configuration metadata
88. **[PLANNED] `cloud-public-metrics-endpoint-hint`** — public metrics endpoint hint public cloud/service configuration metadata
89. **[PLANNED] `cloud-public-well-known-resource-hint`** — public well known resource hint public cloud/service configuration metadata
90. **[PLANNED] `cloud-public-robots-policy-hint`** — public robots policy hint public cloud/service configuration metadata
91. **[PLANNED] `cloud-public-sitemap-policy-hint`** — public sitemap policy hint public cloud/service configuration metadata
92. **[PLANNED] `cloud-public-security-contact-hint`** — public security contact hint public cloud/service configuration metadata
93. **[PLANNED] `cloud-public-domain-verification-hint`** — public domain verification hint public cloud/service configuration metadata
94. **[PLANNED] `cloud-public-site-association-hint`** — public site association hint public cloud/service configuration metadata
95. **[PLANNED] `cloud-public-auth-discovery-hint`** — public auth discovery hint public cloud/service configuration metadata
96. **[PLANNED] `cloud-public-mail-policy-hint`** — public mail policy hint public cloud/service configuration metadata
97. **[PLANNED] `cloud-public-cdn-cache-hint`** — public cdn cache hint public cloud/service configuration metadata
98. **[PLANNED] `cloud-public-edge-location-hint`** — public edge location hint public cloud/service configuration metadata
99. **[PLANNED] `cloud-public-cloud-region-hint`** — public cloud region hint public cloud/service configuration metadata
100. **[PLANNED] `cloud-dns-provider-hint-summary-01`** — dns provider hint public cloud/service configuration metadata (normalized summary variant)

## Public Document Metadata

1. **[READY] `document-robots-policy`** — Summarize public robots.txt directives
2. **[READY] `document-security-policy`** — Summarize public security.txt fields
3. **[READY] `document-sitemap-locations`** — List public sitemap locations
4. **[PLANNED] `doc-robots-txt`** — robots txt public document discovery and metadata
5. **[PLANNED] `doc-security-txt`** — security txt public document discovery and metadata
6. **[PLANNED] `doc-sitemap-xml`** — sitemap xml public document discovery and metadata
7. **[PLANNED] `doc-sitemap-index`** — sitemap index public document discovery and metadata
8. **[PLANNED] `doc-sitemap-url-count`** — sitemap url count public document discovery and metadata
9. **[PLANNED] `doc-sitemap-lastmod-summary`** — sitemap lastmod summary public document discovery and metadata
10. **[PLANNED] `doc-sitemap-changefreq-summary`** — sitemap changefreq summary public document discovery and metadata
11. **[PLANNED] `doc-sitemap-priority-summary`** — sitemap priority summary public document discovery and metadata
12. **[PLANNED] `doc-rss-feed`** — rss feed public document discovery and metadata
13. **[PLANNED] `doc-atom-feed`** — atom feed public document discovery and metadata
14. **[PLANNED] `doc-json-feed`** — json feed public document discovery and metadata
15. **[PLANNED] `doc-humans-txt`** — humans txt public document discovery and metadata
16. **[PLANNED] `doc-ads-txt`** — ads txt public document discovery and metadata
17. **[PLANNED] `doc-app-ads-txt`** — app ads txt public document discovery and metadata
18. **[PLANNED] `doc-security-md`** — security md public document discovery and metadata
19. **[PLANNED] `doc-code-of-conduct`** — code of conduct public document discovery and metadata
20. **[PLANNED] `doc-contributing-md`** — contributing md public document discovery and metadata
21. **[PLANNED] `doc-support-md`** — support md public document discovery and metadata
22. **[PLANNED] `doc-readme-md`** — readme md public document discovery and metadata
23. **[PLANNED] `doc-changelog-md`** — changelog md public document discovery and metadata
24. **[PLANNED] `doc-license-file`** — license file public document discovery and metadata
25. **[PLANNED] `doc-notice-file`** — notice file public document discovery and metadata
26. **[PLANNED] `doc-citation-file`** — citation file public document discovery and metadata
27. **[PLANNED] `doc-funding-yml`** — funding yml public document discovery and metadata
28. **[PLANNED] `doc-codeowners-file`** — codeowners file public document discovery and metadata
29. **[PLANNED] `doc-editorconfig-file`** — editorconfig file public document discovery and metadata
30. **[PLANNED] `doc-gitignore-file`** — gitignore file public document discovery and metadata
31. **[PLANNED] `doc-dockerignore-file`** — dockerignore file public document discovery and metadata
32. **[PLANNED] `doc-npmrc-file`** — npmrc file public document discovery and metadata
33. **[PLANNED] `doc-nvmrc-file`** — nvmrc file public document discovery and metadata
34. **[PLANNED] `doc-python-version-file`** — python version file public document discovery and metadata
35. **[PLANNED] `doc-tool-versions-file`** — tool versions file public document discovery and metadata
36. **[PLANNED] `doc-editor-settings`** — editor settings public document discovery and metadata
37. **[PLANNED] `doc-well-known-directory`** — well known directory public document discovery and metadata
38. **[PLANNED] `doc-well-known-security`** — well known security public document discovery and metadata
39. **[PLANNED] `doc-well-known-change-password`** — well known change password public document discovery and metadata
40. **[PLANNED] `doc-well-known-host-meta`** — well known host meta public document discovery and metadata
41. **[PLANNED] `doc-well-known-webfinger`** — well known webfinger public document discovery and metadata
42. **[PLANNED] `doc-well-known-openid`** — well known openid public document discovery and metadata
43. **[PLANNED] `doc-well-known-mta-sts`** — well known mta sts public document discovery and metadata
44. **[PLANNED] `doc-well-known-dnt`** — well known dnt public document discovery and metadata
45. **[PLANNED] `doc-well-known-assetlinks`** — well known assetlinks public document discovery and metadata
46. **[PLANNED] `doc-well-known-apple-association`** — well known apple association public document discovery and metadata
47. **[PLANNED] `doc-well-known-nodeinfo`** — well known nodeinfo public document discovery and metadata
48. **[PLANNED] `doc-well-known-oauth-authorization-server`** — well known oauth authorization server public document discovery and metadata
49. **[PLANNED] `doc-well-known-oauth-protected-resource`** — well known oauth protected resource public document discovery and metadata
50. **[PLANNED] `doc-well-known-jwks`** — well known jwks public document discovery and metadata
51. **[PLANNED] `doc-well-known-acme-challenge`** — well known acme challenge public document discovery and metadata
52. **[PLANNED] `doc-well-known-caldav`** — well known caldav public document discovery and metadata
53. **[PLANNED] `doc-well-known-carddav`** — well known carddav public document discovery and metadata
54. **[PLANNED] `doc-well-known-time`** — well known time public document discovery and metadata
55. **[PLANNED] `doc-well-known-traffic-advice`** — well known traffic advice public document discovery and metadata
56. **[PLANNED] `doc-well-known-webmanifest`** — well known webmanifest public document discovery and metadata
57. **[PLANNED] `doc-well-known-site-association`** — well known site association public document discovery and metadata
58. **[PLANNED] `doc-well-known-resource-inventory`** — well known resource inventory public document discovery and metadata
59. **[PLANNED] `doc-public-pdf-metadata`** — public pdf metadata public document discovery and metadata
60. **[PLANNED] `doc-public-docx-metadata`** — public docx metadata public document discovery and metadata
61. **[PLANNED] `doc-public-xlsx-metadata`** — public xlsx metadata public document discovery and metadata
62. **[PLANNED] `doc-public-pptx-metadata`** — public pptx metadata public document discovery and metadata
63. **[PLANNED] `doc-public-csv-metadata`** — public csv metadata public document discovery and metadata
64. **[PLANNED] `doc-public-ics-metadata`** — public ics metadata public document discovery and metadata
65. **[PLANNED] `doc-public-vcard-metadata`** — public vcard metadata public document discovery and metadata
66. **[PLANNED] `doc-public-opml-metadata`** — public opml metadata public document discovery and metadata
67. **[PLANNED] `doc-public-epub-metadata`** — public epub metadata public document discovery and metadata
68. **[PLANNED] `doc-public-svg-metadata`** — public svg metadata public document discovery and metadata
69. **[PLANNED] `doc-public-image-metadata`** — public image metadata public document discovery and metadata
70. **[PLANNED] `doc-public-font-metadata`** — public font metadata public document discovery and metadata
71. **[PLANNED] `doc-public-archive-metadata`** — public archive metadata public document discovery and metadata
72. **[PLANNED] `doc-public-source-map-presence`** — public source map presence public document discovery and metadata
73. **[PLANNED] `doc-public-api-spec-metadata`** — public api spec metadata public document discovery and metadata
74. **[PLANNED] `doc-public-openapi-metadata`** — public openapi metadata public document discovery and metadata
75. **[PLANNED] `doc-public-graphql-schema-metadata`** — public graphql schema metadata public document discovery and metadata
76. **[PLANNED] `doc-public-protobuf-metadata`** — public protobuf metadata public document discovery and metadata
77. **[PLANNED] `doc-public-json-schema-metadata`** — public json schema metadata public document discovery and metadata
78. **[PLANNED] `doc-public-xml-schema-metadata`** — public xml schema metadata public document discovery and metadata
79. **[PLANNED] `doc-public-feed-metadata`** — public feed metadata public document discovery and metadata
80. **[PLANNED] `doc-public-document-language`** — public document language public document discovery and metadata
