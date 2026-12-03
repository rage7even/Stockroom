# Stockroom contributions

Commit inventory for Team 1, prepared on 3 December 2026. It covers **143 unique commits** reachable from the two public GitHub branches before this record was added. The snapshot ends at [`1c0695b`](https://github.com/rage7even/Stockroom/commit/1c0695b014a3ff4cdfbfb9a2f7fed7548d8e0393) on `main` and [`c886fa0`](https://github.com/rage7even/Stockroom/commit/c886fa07036eea025f1ab9a31950d1d2e3749a97) on `stockroom-study-improvements`.

Each table is grouped by the member responsible for explaining or verifying that area. Git records **140 commits under `rage7even`** and **3 under `Oren`**, both from Oren’s integration account. The team exchanged changes as Telegram ZIPs. The responsibility grouping follows the defence guides and changed files. Commits from the four other student accounts could not be verified in either public branch. The two merges [`4fc1b73`](https://github.com/rage7even/Stockroom/commit/4fc1b732d24c8c7766be30d2f00a5360c799df7f) and [`c936e72`](https://github.com/rage7even/Stockroom/commit/c936e7275176985511d8601d056841d8ea9b1e58) also carry a Copilot co-author trailer.

Git records main and classroom variants with different hashes. Both are shown when both hashes are present, so a count of entries also includes merges, documentation and parallel commits.

[Continue to current GitHub history](https://github.com/rage7even/Stockroom/commits/stockroom-study-improvements)

## Team responsibility index

| Member | Work area | Defence assignment | Entries |
| --- | --- | --- | ---: |
| [Aksungkar](#aksungkar) ([`Aksunkar7`](https://github.com/Aksunkar7)) | Backend and access | [`a2d55c0`](https://github.com/rage7even/Stockroom/commit/a2d55c081cd94ecf93bf3ed8a3a7e0fcfe29754e) | 32 |
| [Akylbek](#akylbek) ([`aSeidilda`](https://github.com/aSeidilda)) | Database and migrations | [`2d66ecb`](https://github.com/rage7even/Stockroom/commit/2d66ecb151a9519fd2fda536affc8e1bd30d4ddd) | 13 |
| [Nurdaulet](#nurdaulet) ([`NdLT50`](https://github.com/NdLT50)) | Frontend | [`2f8083c`](https://github.com/rage7even/Stockroom/commit/2f8083cc8036ade945f4449079de769fe4deb6b2) | 22 |
| [Dias](#dias) ([`Serik-Dias`](https://github.com/Serik-Dias)) | QA and notifications | [`673c75e`](https://github.com/rage7even/Stockroom/commit/673c75eea2e255b4461af4c23438bacecda71a09) | 17 |
| [Oren](#oren) ([`rage7even`](https://github.com/rage7even)) | Integration, deployment and barcode | [`3afd984`](https://github.com/rage7even/Stockroom/commit/3afd9846375109886ac36f11b1b4a5d61cebd532) | 56 |
| [Shared changes](#shared-changes) | Cross-team implementation | Cross-team | 3 |

## Aksungkar

Aksungkar owns the defence walkthrough for order and receipt logic, staff access, session revocation and API validation.

| Description | Commit | Git author |
| --- | --- | --- |
| Reserve emergency stock corrections for administrators | [`e8b3241`](https://github.com/rage7even/Stockroom/commit/e8b3241618cff8fa1ee6b1200b3918065effc6f3) | `rage7even` |
| Expose warehouse health and administration endpoints | [`7d95a09`](https://github.com/rage7even/Stockroom/commit/7d95a09153c29891b0d5353854f796417c56f7f6) | `rage7even` |
| Add filtered movement reports and safe CSV export | [`64d5b08`](https://github.com/rage7even/Stockroom/commit/64d5b08371fb0293709e188c37ff2dbb6cbc3d1b) | `rage7even` |
| Protect stock corrections and make order posting retry-safe | [`b0005f0`](https://github.com/rage7even/Stockroom/commit/b0005f049cba1163e537b77b57797679a131b7b0) | `rage7even` |
| Throttle login attempts by account and source address | [`583b26e`](https://github.com/rage7even/Stockroom/commit/583b26e76f5b897232cb04ef5dd4f24167c6eb0a) | `rage7even` |
| Allow application administrators to manage support issues | [`f0f9105`](https://github.com/rage7even/Stockroom/commit/f0f910533e0c42370ef1da1593b7e9d6f45b4bf0) | `rage7even` |
| Prevent duplicate purchase orders on network retries | [`d2e4dbb`](https://github.com/rage7even/Stockroom/commit/d2e4dbbe3dd25e16bb168fd0af9df9e0277a83a2) | `rage7even` |
| Lock products in stable order before reserving stock | [`f4e410a`](https://github.com/rage7even/Stockroom/commit/f4e410af02221ab5e969c4ce5ea261437f45f99b) | `rage7even` |
| Add stock counts with second-person approval | [`b0410ad`](https://github.com/rage7even/Stockroom/commit/b0410ad3f65578e8a03bec3ba8f88405f5d3985e) | `rage7even` |
| Require account changes through audited staff workflow | [`b1650a9`](https://github.com/rage7even/Stockroom/commit/b1650a9bf65c2632ea7e5e4612479e68aed57ea1) | `rage7even` |
| Add audited staff account lifecycle and session revocation | [`70d648f`](https://github.com/rage7even/Stockroom/commit/70d648f7666f2a2c897c357b0e059620a38f8812) | `rage7even` |
| Document Aksungar backend and access responsibilities | [`a2d55c0`](https://github.com/rage7even/Stockroom/commit/a2d55c081cd94ecf93bf3ed8a3a7e0fcfe29754e) | `rage7even` |
| Reject public demo passwords in production | [`82a12d3`](https://github.com/rage7even/Stockroom/commit/82a12d3bffe5c4c5ca820bca36e82aba6adb89a7) | `rage7even` |
| Reserve emergency stock corrections for administrators | [`330e42f`](https://github.com/rage7even/Stockroom/commit/330e42f9157b634ed369b29b2a34110870080b4e) | `rage7even` |
| Expose warehouse health and administration endpoints | [`0193ef9`](https://github.com/rage7even/Stockroom/commit/0193ef90d972ff6785b1a9b9e90a640eb4f3b91e) | `rage7even` |
| Add filtered movement reports and safe CSV export | [`73f87c8`](https://github.com/rage7even/Stockroom/commit/73f87c83da8b9493dbc4d38a2770b71a71950190) | `rage7even` |
| Protect stock corrections and make order posting retry-safe | [`5998218`](https://github.com/rage7even/Stockroom/commit/59982180da30987a5f8c67a98d888a8c26b295da) | `rage7even` |
| Throttle login attempts by account and source address | [`c1ddf8e`](https://github.com/rage7even/Stockroom/commit/c1ddf8e54b2835a0191618dca0be65eee103e008) | `rage7even` |
| Allow application administrators to manage support issues | [`805f504`](https://github.com/rage7even/Stockroom/commit/805f504ff4d2dfd875ae4f19ce3047c35ee9782b) | `rage7even` |
| Prevent duplicate purchase orders on network retries | [`49af297`](https://github.com/rage7even/Stockroom/commit/49af2973ce70819c7d8865048fc7062c9e289c52) | `rage7even` |
| Lock products in stable order before reserving stock | [`1804352`](https://github.com/rage7even/Stockroom/commit/180435244191b891965d0da7345c191a49785eb3) | `rage7even` |
| Add stock counts with second-person approval | [`490a03e`](https://github.com/rage7even/Stockroom/commit/490a03ed53abff177a36730b5fd5fb70f20b9e8c) | `rage7even` |
| Require account changes through audited staff workflow | [`b6afbec`](https://github.com/rage7even/Stockroom/commit/b6afbecd24a5f3438068eba9bd8bf366bff525cc) | `rage7even` |
| Add audited staff account lifecycle and session revocation | [`4cf30f1`](https://github.com/rage7even/Stockroom/commit/4cf30f109707b6aaa04da09ad71620e75cdbd036) | `rage7even` |
| Verify recovery email and password changes in profile | [`627d0bb`](https://github.com/rage7even/Stockroom/commit/627d0bb228e3779313eff79660a3c5a539bfa065) | `rage7even` |
| Add Aksungkar's backend defence guide | [`b2140b7`](https://github.com/rage7even/Stockroom/commit/b2140b7ff3773fba2d55aaa887ab4d296851ef75) | `rage7even` |
| Register inventory models in Django admin | [`3fb1cfc`](https://github.com/rage7even/Stockroom/commit/3fb1cfcff83f3ed14ba09b43940f010554680ad6) | `rage7even` |
| Add inventory HTTP views and serializers | [`15382bc`](https://github.com/rage7even/Stockroom/commit/15382bcaf057f15ba2e0f37d825d237e2bf70ebc) | `rage7even` |
| Add catalogue, support and returns utilities | [`e5ac739`](https://github.com/rage7even/Stockroom/commit/e5ac7398cd8ba66473848af714767469eb41328e) | `rage7even` |
| Add supplier purchase and receipt operations | [`00be167`](https://github.com/rage7even/Stockroom/commit/00be167b80211aadc2e9199a8d5324fadcca6ab0) | `rage7even` |
| Add server-side order cart operations | [`4960f1c`](https://github.com/rage7even/Stockroom/commit/4960f1c4bde43095dcec142fd86e4fc8f73e0fff) | `rage7even` |
| Add inventory transaction services | [`fa4051f`](https://github.com/rage7even/Stockroom/commit/fa4051fea929f352403dee95c4055b9b63cf886d) | `rage7even` |

## Akylbek

Akylbek covers relationships, constraints, indexes, catalogue data, immutable audit and database reconciliation.

| Description | Commit | Git author |
| --- | --- | --- |
| Add warehouse ledger and production account checks | [`c4f1565`](https://github.com/rage7even/Stockroom/commit/c4f15654501b42b7df9fcbf3ca45cbaad00036fd) | `rage7even` |
| Protect administrative audit from updates and deletion | [`19d80a7`](https://github.com/rage7even/Stockroom/commit/19d80a7a04691608d253cd6b71b90845b0e23e4c) | `rage7even` |
| Add warehouse audit, count and retry receipt models | [`adb24bd`](https://github.com/rage7even/Stockroom/commit/adb24bdc8505647a173c9980f47574fdc4400085) | `rage7even` |
| Document Akylbek database responsibilities | [`2d66ecb`](https://github.com/rage7even/Stockroom/commit/2d66ecb151a9519fd2fda536affc8e1bd30d4ddd) | `rage7even` |
| Prevent demo seeding into production databases | [`c5ee097`](https://github.com/rage7even/Stockroom/commit/c5ee09760f21c164a0001ef84b786068dd0522a8) | `rage7even` |
| Add warehouse ledger and production account checks | [`39cc2c2`](https://github.com/rage7even/Stockroom/commit/39cc2c2649d1fb0ab9152c46d16c70da10afe8b9) | `rage7even` |
| Protect administrative audit from updates and deletion | [`e5b7a1d`](https://github.com/rage7even/Stockroom/commit/e5b7a1d6b537067b5529b0122db1faac4c6a13da) | `rage7even` |
| Add warehouse audit, count and retry receipt models | [`099a883`](https://github.com/rage7even/Stockroom/commit/099a883e7c362a843e7b85e68098c191326f13af) | `rage7even` |
| Add schema for order verification recovery and chat | [`bfbbf8e`](https://github.com/rage7even/Stockroom/commit/bfbbf8e8f593d16c5483fb9a0c2eda5d62f38187) | `rage7even` |
| Add Akylbek's database defence guide | [`7f690ba`](https://github.com/rage7even/Stockroom/commit/7f690bae8b1b81048600d62fa98f604f371590c5) | `rage7even` |
| Add SQLite demo fixture and warehouse queries | [`0d62845`](https://github.com/rage7even/Stockroom/commit/0d628450990d5d3dad72f49017a1b19efad43d86) | `rage7even` |
| Add inventory seed commands and sample catalogue | [`1e12520`](https://github.com/rage7even/Stockroom/commit/1e12520d012c5f09a46a3ded97fbf7a1e71d41c9) | `rage7even` |
| Add inventory models and SQLite migrations | [`43cf133`](https://github.com/rage7even/Stockroom/commit/43cf133b1ce85041f91dd69ee54adc2e76d9b594) | `rage7even` |

## Nurdaulet

Nurdaulet covers catalogue filters, purchase and receiving screens, staff access screens, and responsive navigation.

| Description | Commit | Git author |
| --- | --- | --- |
| Add dated movement search and CSV download | [`5a1aa42`](https://github.com/rage7even/Stockroom/commit/5a1aa4294bb7cb00fe9e5948008af27060ead5d5) | `rage7even` |
| Connect role-aware warehouse navigation | [`23be0cc`](https://github.com/rage7even/Stockroom/commit/23be0ccac083041bfe087f6b0658c9178e789568) | `rage7even` |
| Add stock count and review screen | [`e48c34d`](https://github.com/rage7even/Stockroom/commit/e48c34d858285b055ee24b9d452d248617d3d35b) | `rage7even` |
| Add staff administration screen | [`f0f2ce2`](https://github.com/rage7even/Stockroom/commit/f0f2ce2927564c9761921d112ab2b1f31a24aa3d) | `rage7even` |
| Document Nurdaulet frontend responsibilities | [`2f8083c`](https://github.com/rage7even/Stockroom/commit/2f8083cc8036ade945f4449079de769fe4deb6b2) | `rage7even` |
| Wrap movement report filters on smaller screens | [`6ba9288`](https://github.com/rage7even/Stockroom/commit/6ba9288b140c7c5f50c05b55a4113803ace0591f) | `rage7even` |
| Hide demo shortcuts in production login | [`5a1061e`](https://github.com/rage7even/Stockroom/commit/5a1061e78b9d3b7206ee903baa5fd7976a60ed21) | `rage7even` |
| Add dated movement search and CSV download | [`8288a72`](https://github.com/rage7even/Stockroom/commit/8288a729a4c0d6acc226be89527998ca05213663) | `rage7even` |
| Connect role-aware warehouse navigation | [`b72b028`](https://github.com/rage7even/Stockroom/commit/b72b02878df2019f7abde3162f462c2b40a1fcf5) | `rage7even` |
| Add stock count and review screen | [`08711d1`](https://github.com/rage7even/Stockroom/commit/08711d12880269610332196989930a65e40afb55) | `rage7even` |
| Add staff administration screen | [`c6fe9a3`](https://github.com/rage7even/Stockroom/commit/c6fe9a31770ca16cc078064a987cd44bf8ff3b95) | `rage7even` |
| Add Nurdaulet's frontend defence guide | [`ca79770`](https://github.com/rage7even/Stockroom/commit/ca7977059f207843707514fdccb35647d8151f82) | `rage7even` |
| Add persistent light and dark themes | [`376c448`](https://github.com/rage7even/Stockroom/commit/376c448eaae972f0563582c8ade3579cd8e111c9) | `rage7even` |
| Switch the Angular workspace and launchers to the inventory API | [`a810dec`](https://github.com/rage7even/Stockroom/commit/a810dec9e9d52da2e83c97039594d130545f4592) | `rage7even` |
| Add staff profile and issue reporting screens | [`a3bb1c7`](https://github.com/rage7even/Stockroom/commit/a3bb1c70b0d56b5599f511ddadddc6aa68b41598) | `rage7even` |
| Add catalogue CSV import screen | [`021a86b`](https://github.com/rage7even/Stockroom/commit/021a86ba08c16e032964b6a0d38d76236e1b0900) | `rage7even` |
| Add return queue screen | [`9b108b8`](https://github.com/rage7even/Stockroom/commit/9b108b8c7901da1d0656f5e6429620e29732be72) | `rage7even` |
| Add draft sales cart screen | [`65cbc10`](https://github.com/rage7even/Stockroom/commit/65cbc105b2a657c0ac012d457237a8d2aa83423f) | `rage7even` |
| Add purchase receiving and barcode matching screen | [`c06008b`](https://github.com/rage7even/Stockroom/commit/c06008be560cf76246cfa775de6b19b8c63b02bf) | `rage7even` |
| Add purchase order screen | [`a0c82b4`](https://github.com/rage7even/Stockroom/commit/a0c82b4cfdba3e5371a6da48ad57e0b879e40c3b) | `rage7even` |
| Add supplier management screen | [`c38ca7b`](https://github.com/rage7even/Stockroom/commit/c38ca7bf64911f23c967be236befbcdb0cab5aa4) | `rage7even` |
| Add purchase workflow types and status labels | [`769640f`](https://github.com/rage7even/Stockroom/commit/769640fb54effe8a4dd3310ffffed626c323a381) | `rage7even` |

## Dias

Dias covers regression tests, notification evidence, concurrent operations, release smoke tests and recovery verification.

| Description | Commit | Git author |
| --- | --- | --- |
| Test competing orders and concurrent receipt retries | [`197d149`](https://github.com/rage7even/Stockroom/commit/197d1497f1d3223012dbe1817c02c98db78fc3b2) | `rage7even` |
| Test staff access, inventory counts and retry-safe posting | [`e3324a8`](https://github.com/rage7even/Stockroom/commit/e3324a80fc1de32e41ff81118196eca147c01655) | `rage7even` |
| Record Defence 5 validation evidence and limitations | [`31fe1f7`](https://github.com/rage7even/Stockroom/commit/31fe1f79abb3af5b883a56c9ba92137cea8ddff5) | `rage7even` |
| Document Dias QA and recovery responsibilities | [`673c75e`](https://github.com/rage7even/Stockroom/commit/673c75eea2e255b4461af4c23438bacecda71a09) | `rage7even` |
| Run warehouse checks on main pushes and pull requests | [`a4a2406`](https://github.com/rage7even/Stockroom/commit/a4a24065549c461ed8436114ae8d5ac342ad0749) | `rage7even` |
| Verify production release, HTTP service and backup restoration | [`95c624b`](https://github.com/rage7even/Stockroom/commit/95c624baa9b017898ea330dd86980f90a6e58569) | `rage7even` |
| Test competing orders and concurrent receipt retries | [`8bb1b04`](https://github.com/rage7even/Stockroom/commit/8bb1b04c4948df29d0155c627bf8959836e7f85f) | `rage7even` |
| Test staff access, inventory counts and retry-safe posting | [`ea0ad60`](https://github.com/rage7even/Stockroom/commit/ea0ad60ef23b472c318c47297f0819d444a868b0) | `rage7even` |
| Document the Week 13 defence and test results | [`65116c4`](https://github.com/rage7even/Stockroom/commit/65116c40317bb719e7c7287df4e810c27ec48a6c) | `rage7even` |
| Add Dias's QA and notifications defence guide | [`786d2f6`](https://github.com/rage7even/Stockroom/commit/786d2f6af5917720412896e7b9bc94868dad8cb6) | `rage7even` |
| Add inventory verification evidence and reports | [`fb4bafd`](https://github.com/rage7even/Stockroom/commit/fb4bafd5a6237aebee86863ae4559ed26f5f6ba1) | `rage7even` |
| Update the manual warehouse test checklist | [`739c5fb`](https://github.com/rage7even/Stockroom/commit/739c5fbf4b2977ea2db5eb46964033c99c15d5b2) | `rage7even` |
| Replace legacy QA scripts with inventory HTTP checks | [`3ad73b0`](https://github.com/rage7even/Stockroom/commit/3ad73b0d0a3889e3c7988a65732791f815f5f14e) | `rage7even` |
| Add warehouse notifications panel | [`c36eec0`](https://github.com/rage7even/Stockroom/commit/c36eec01fefd9ce0a0c0ac5db2ae0b29a3d203e4) | `rage7even` |
| Add supplier purchase and receiving tests | [`0d77ca3`](https://github.com/rage7even/Stockroom/commit/0d77ca3969b95d6df830f6687330e3630d08f4fc) | `rage7even` |
| Add catalogue and returns regression tests | [`261a216`](https://github.com/rage7even/Stockroom/commit/261a216a6cc7a8633fdc0d90368978fad41356bb) | `rage7even` |
| Add baseline inventory API tests | [`da2f3ff`](https://github.com/rage7even/Stockroom/commit/da2f3ff3f3ebec2de45a5b27da1495db77d86f79) | `rage7even` |

## Oren

Oren covers shared integration, publication, barcode scanning, localisation, recovery and the deployment pipeline.

| Description | Commit | Git author |
| --- | --- | --- |
| Link the live Stockroom demo in the README | [`c886fa0`](https://github.com/rage7even/Stockroom/commit/c886fa07036eea025f1ab9a31950d1d2e3749a97) | `rage7even` |
| Publish Team 1 end-term materials on the default branch | [`4354b2a`](https://github.com/rage7even/Stockroom/commit/4354b2ab4f8f480cf0363c9e8803d2057b0237a1) | `rage7even` |
| Keep Defence 5 materials local on the study branch | [`5e8b76e`](https://github.com/rage7even/Stockroom/commit/5e8b76e7ef8c63400d55eacf08398d60cf72ee6b) | `rage7even` |
| Merge the main branch into the classroom branch | [`4fc1b73`](https://github.com/rage7even/Stockroom/commit/4fc1b732d24c8c7766be30d2f00a5360c799df7f) | `rage7even` |
| Document the free Render demo and warehouse controls | [`cb9e50b`](https://github.com/rage7even/Stockroom/commit/cb9e50bfaaf34a16cb1c9b377d6c53fbdcdc7db3) | `rage7even` |
| Run the classroom demo on Render Free | [`3b2e14c`](https://github.com/rage7even/Stockroom/commit/3b2e14c493252d248cd0817804a23b919e4cd2b0) | `rage7even` |
| Keep team defence materials local | [`ab5c895`](https://github.com/rage7even/Stockroom/commit/ab5c8954052ba2cec6cc3d03578212c558b70a93) | `rage7even` |
| Validate backup references and close SQLite handles | [`c5a999d`](https://github.com/rage7even/Stockroom/commit/c5a999dc5f1b3c14261222196254c565211cf4f4) | `rage7even` |
| Translate warehouse controls into Russian and Kazakh | [`85bea35`](https://github.com/rage7even/Stockroom/commit/85bea35efb62a0836108299e7ff5a3869c16d673) | `rage7even` |
| Preserve posting identifiers across network retries | [`faf6987`](https://github.com/rage7even/Stockroom/commit/faf698765dd5c59d7561707e2a470a8b0bebf2e3) | `rage7even` |
| Return retryable responses when SQLite is busy | [`c066bf0`](https://github.com/rage7even/Stockroom/commit/c066bf078b50e39cd84a7dbac4353f25ddfce297) | `rage7even` |
| Add retry-safe posting receipts for warehouse operations | [`a612dfb`](https://github.com/rage7even/Stockroom/commit/a612dfbaf896df2b668d954cf2206a874d127a77) | `rage7even` |
| Document Team 1 end-term design, demo evidence and AI use | [`1c0695b`](https://github.com/rage7even/Stockroom/commit/1c0695b014a3ff4cdfbfb9a2f7fed7548d8e0393) | `rage7even` |
| Keep team defence materials out of main | [`5dee1f0`](https://github.com/rage7even/Stockroom/commit/5dee1f0ff408a3eb84d5a8c916451c9185899457) | `rage7even` |
| Update staff and recovery user guides | [`2b8aa81`](https://github.com/rage7even/Stockroom/commit/2b8aa81eec48749bb6253d82f54dea56b13c0617) | `rage7even` |
| Document Oren architecture and production responsibilities | [`3afd984`](https://github.com/rage7even/Stockroom/commit/3afd9846375109886ac36f11b1b4a5d61cebd532) | `rage7even` |
| Define balanced Defence 5 roles and shared demonstration | [`c68e0a9`](https://github.com/rage7even/Stockroom/commit/c68e0a931a6736b0820a3ad3810085e54113d958) | `rage7even` |
| Document Render release and recovery procedures | [`fcce7fd`](https://github.com/rage7even/Stockroom/commit/fcce7fd9c2921b1c3060a30d726a51e63992e461) | `rage7even` |
| Include recovery utility in production image | [`85b6d2b`](https://github.com/rage7even/Stockroom/commit/85b6d2b23899ef9291503ed5667b472bea68add3) | `rage7even` |
| Add separate Render production deployment configuration | [`6a25d99`](https://github.com/rage7even/Stockroom/commit/6a25d99e0da901075d36911f17ac906169a51f5b) | `rage7even` |
| Support restoring databases on persistent storage | [`041b82b`](https://github.com/rage7even/Stockroom/commit/041b82b6aaa3a596ccc10a694493ad3ee7b196ad) | `rage7even` |
| Validate backup references and close SQLite handles | [`e93a9e2`](https://github.com/rage7even/Stockroom/commit/e93a9e22ab5a34c68af2f9593d3571033abbb2e8) | `rage7even` |
| Back up and validate data during production releases | [`10a45c2`](https://github.com/rage7even/Stockroom/commit/10a45c26a0e00ebd060c3191b727d90df90a7797) | `rage7even` |
| Serve production traffic with Waitress and scheduled backups | [`952b840`](https://github.com/rage7even/Stockroom/commit/952b840397ac479f445fefd5836e1eb93907a124) | `rage7even` |
| Add secure initial administrator bootstrap | [`2d8a9c8`](https://github.com/rage7even/Stockroom/commit/2d8a9c8c0fa2ce063d2877b7c46ba700a16ae17b) | `rage7even` |
| Add strict production configuration and WSGI dependencies | [`a0ed131`](https://github.com/rage7even/Stockroom/commit/a0ed13177d22dd595f854d6a1079920450616670) | `rage7even` |
| Translate warehouse controls into Russian and Kazakh | [`623290f`](https://github.com/rage7even/Stockroom/commit/623290ff5386f078b58cc408c55ff660e00c0a90) | `rage7even` |
| Preserve posting identifiers across network retries | [`9696900`](https://github.com/rage7even/Stockroom/commit/96969003e5eccf43222cbccdf60fcd2dd2ef3e11) | `rage7even` |
| Return retryable responses when SQLite is busy | [`d0399d5`](https://github.com/rage7even/Stockroom/commit/d0399d5ae22a4be29cde2844af4fc28becdcc556) | `rage7even` |
| Add retry-safe posting receipts for warehouse operations | [`d5e9b78`](https://github.com/rage7even/Stockroom/commit/d5e9b78d05f010fbc2836ede6731b2c2af9b36b8) | `rage7even` |
| Integrate the classroom branch into the main branch | [`66a73c2`](https://github.com/rage7even/Stockroom/commit/66a73c23b5a8f79f68f2eb86fdf5833f569a747e) | `rage7even` |
| Enable demo email setup with a temporary deployment key | [`d68475b`](https://github.com/rage7even/Stockroom/commit/d68475b6a64ef6f15db6ea969930a8c4c5283f90) | `rage7even` |
| Merge classroom updates through pull request #2 | [`fe13024`](https://github.com/rage7even/Stockroom/commit/fe13024adf25bdcece2111681e93c04e6050a7af) | `Oren` |
| Improve camera scanning of on-screen Code 128 labels | [`8895489`](https://github.com/rage7even/Stockroom/commit/889548958139533db7b4e2b49cf7292a46894e70) | `rage7even` |
| Add a phone-scannable QR label for the Baseus charger | [`1b753ef`](https://github.com/rage7even/Stockroom/commit/1b753ef644b98ffa3e89af117bb46187ff7d2995) | `rage7even` |
| Configure Django for the Render deployment | [`fe4c37f`](https://github.com/rage7even/Stockroom/commit/fe4c37f8135642d49ca131dee8a31de018a724f7) | `Oren` |
| Merge classroom updates through pull request #1 | [`27ae77e`](https://github.com/rage7even/Stockroom/commit/27ae77e70f03b65c7e32f264a5668765b58d74f0) | `Oren` |
| Merge the main branch into the classroom branch for Defence 3 | [`c936e72`](https://github.com/rage7even/Stockroom/commit/c936e7275176985511d8601d056841d8ea9b1e58) | `rage7even` |
| Keep defence materials out of the public repository | [`0c71bfa`](https://github.com/rage7even/Stockroom/commit/0c71bfac1fda9fbb42aba5d40aec634a6dd491ef) | `rage7even` |
| Add Stockroom user and developer guides | [`691b3ea`](https://github.com/rage7even/Stockroom/commit/691b3ea81dbf23f265b17bf9af5f324a9fa6100f) | `rage7even` |
| Add Oren's full-stack barcode defence guide | [`37266f2`](https://github.com/rage7even/Stockroom/commit/37266f26980f674d7a4b9992020fe22a12ee4677) | `rage7even` |
| Document the third defence demo and speaking order | [`6d9805a`](https://github.com/rage7even/Stockroom/commit/6d9805a7c9a2e176ca7cdd8f289a7723b2943d05) | `rage7even` |
| Add the second defence rehearsal materials | [`302f67e`](https://github.com/rage7even/Stockroom/commit/302f67ec778355cafb8dade4bf155e60ecc39509) | `rage7even` |
| Add the Russian project README | [`f885f8f`](https://github.com/rage7even/Stockroom/commit/f885f8fa14b4b562030833e19bf1aa4ca580b934) | `rage7even` |
| Update the English project README | [`2ef1ba3`](https://github.com/rage7even/Stockroom/commit/2ef1ba37dc8a2c2db170dbab8818d7a30799b7b9) | `rage7even` |
| Document Windows and WSL startup | [`95efbb6`](https://github.com/rage7even/Stockroom/commit/95efbb6b4ad05fab304ac087ae97c63f6480bade) | `rage7even` |
| Replace legacy API docs with a developer guide | [`fd1e1f0`](https://github.com/rage7even/Stockroom/commit/fd1e1f0a916b692e207bd9569490d0af1dd86f23) | `rage7even` |
| Add the Stockroom user guide | [`c2595df`](https://github.com/rage7even/Stockroom/commit/c2595df2ecc0ec882b3be12ac7722ec7aa0e5936) | `rage7even` |
| Remove the obsolete API request examples | [`54ad84f`](https://github.com/rage7even/Stockroom/commit/54ad84f1feadd9b946b59c760217249264314dd7) | `rage7even` |
| Replace the legacy SQLite backup restore command | [`7532087`](https://github.com/rage7even/Stockroom/commit/7532087b196d791aa85980d6394373b883113e9b) | `rage7even` |
| Add Docker build and Compose configuration | [`0b32932`](https://github.com/rage7even/Stockroom/commit/0b32932c0ae920e60d7ef9f62306250ae94aa37e) | `rage7even` |
| Add request identifiers for safe retries | [`6641155`](https://github.com/rage7even/Stockroom/commit/664115551c7f02f4758fbe4edf001cabdee67f55) | `rage7even` |
| Add camera and handheld barcode scanning | [`fcdf669`](https://github.com/rage7even/Stockroom/commit/fcdf669502a43d7872c71340406977d615fd4000) | `rage7even` |
| Add Code 128 barcode rendering and decoding | [`336b6c2`](https://github.com/rage7even/Stockroom/commit/336b6c262d27afe0f1c2c6d2aa296bae791e9366) | `rage7even` |
| Wire the inventory backend and its maintenance commands | [`9696f64`](https://github.com/rage7even/Stockroom/commit/9696f640e0f8fe5c64087280cccaeeee5d1d66a8) | `rage7even` |
| Update Git exclusions for local Stockroom files | [`9dd2340`](https://github.com/rage7even/Stockroom/commit/9dd2340a1bd29472abf2073dfea435a053dd40bf) | `rage7even` |

## Shared changes

These revisions combine several work areas in one commit.

| Description | Commit | Git author |
| --- | --- | --- |
| Add Week 13 inventory, chat and recovery workflows, with Russian and Kazakh UI translations | [`e7299b5`](https://github.com/rage7even/Stockroom/commit/e7299b51ddfc58ea4afa44854030f748f96711ca) | `rage7even` |
| Replace Stockroom with the study version | [`413d115`](https://github.com/rage7even/Stockroom/commit/413d115058c74b04cf685b42b4e226324e7d3363) | `rage7even` |
| Add AI-assisted Stockroom Django and Angular baseline | [`44794b9`](https://github.com/rage7even/Stockroom/commit/44794b935b62698f47502fd8ffd507fb2ec52adf) | `rage7even` |

The scope and Git author fields can be reproduced with `git log main stockroom-study-improvements` from a checkout with both branches.
