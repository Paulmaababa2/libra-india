# LIBRA India: register coverage check

Check run on 24 December 2026 (21:29 UTC) against the register in `data/libra.json`. Before the check the register held 745 entries (data revision 4.0.1). After it, the register holds 747 entries (data revision 4.0.2, portal release 4.3.2).

## 1. Result

No institution on the source lists is missing. Every university on the UGC central and state lists, and every academic institution in the Institutes of National Importance source table, is on the register.

A follow-up check went beyond the source lists. It found two functioning AIIMS with official websites that the source table omits, and both were added:

- AIIMS Rewari, Haryana (in0762);
- AIIMS Awantipora, Jammu and Kashmir (in0763).

Both are added as "Verification pending" and are not scored. AIIMS Darbhanga was checked but not added (section 5). The portal page *Method* now has a section headed "Is every institution on the register?", in English and Hindi, which gives the reason for every group that is not on the register. No score or rank changed.

## 2. Comparison with each source

| Source list | Entries in source | Found on register | Missing | Fetched |
|---|---|---|---|---|
| UGC university details, type 1 (Central Universities) | 57 | 57 | 0 | 23 Dec 2026, fetched again 24 Dec 2026 |
| UGC university details, type 2 (State Universities) | 523 | 523 | 0 | 23 Dec 2026, fetched again 24 Dec 2026 |
| Institutes of National Importance table (follows the Ministry of Education list) | 173 rows | 172 | 0 in scope | Revision of 14 Nov 2026, checked 24 Dec 2026 |

Matching was done on the normalised name and, where names differed, on the website domain. Every match was then read by eye.

- **UGC lists.** Both lists were requested again from the UGC data service on 24 December 2026. The responses are byte-identical to the 23 December copies, so UGC has added no central or state university since the register was built. Copies are kept as `ugc_type1_2026-12-24.json` and `ugc_type2_2026-12-24.json`.
- **Institutes of National Importance.** The Ministry of Education page draws its list with a script, and no list could be read from it, either on 23 December or now. The register therefore follows the public table that reproduces the ministry list. That table was last edited on 14 November 2026, before the register was built, so nothing has been added since. Of its 173 rows:
  - eight are UGC central universities, already on the register from the UGC list, and two (Rashtriya Raksha University and National Forensic Sciences University) are on the register as Specialised institutes;
  - one, the India International Arbitration Centre, was removed in release 4.1 because it is an arbitral body, not an academic institution;
  - every other row is on the register.
- **Naming differences that matched correctly.** Two pairs differ only in wording, not in identity:
  - "Dr. Rajendra Prasad Central Agriculture University" in the source is the same institution as "Dr. Rajendra Prasad Central Agricultural University" (in0022) on the register;
  - the former name of IIEST Shibpur (in0729) is a listed duplicate, as recorded earlier.

## 3. Register entries that come from outside these lists

Two entries do not match any of the three lists, and both are intended:

- Indian Institute of Science, Bengaluru (in0757): a deemed university funded by the Ministry of Education, kept from the earlier GLPIR audit.
- Institute of Teaching and Research in Ayurveda, Jamnagar (in0759): an Institute of National Importance under its own Act, added in the 4.0.1 audit and still marked "Verification pending".

## 4. Repeated names checked

Seven names appear more than once on the register. Each is a separate institution in a different state, or at a different website, and none is a duplicate:

- Agriculture University (Jodhpur and Kota);
- Dr. B. R. Ambedkar University (Andhra Pradesh, Uttar Pradesh and Delhi);
- Dr. B. R. Ambedkar Open University (Andhra Pradesh and Telangana);
- Jawaharlal Nehru Technological University (Telangana and Andhra Pradesh);
- Mahatma Gandhi University (West Bengal and Telangana);
- National Law University (Jodhpur, Odisha and Delhi);
- School of Planning and Architecture (Bhopal, Delhi and Vijayawada).

One website is shared by two entries. King George's Medical University (in0299) and U.P. King George's University of Dental Sciences (in0536) share it because UGC still lists the dental university, which is now the Faculty of Dental Sciences of KGMU. That is already recorded.

## 5. What is outside scope, and therefore not on the register

- **Private universities.** UGC type 3 lists 561 of them. They are excluded by the portal's scope.
- **Deemed-to-be universities.** UGC type 4 lists 166 of them. They are excluded by the same scope rule, with IISc as the one stated exception. Some deemed universities are government-funded, and the UGC list does not say which ones. Including them would need a separate funding check for each one, so this is a known boundary of coverage, not an omission.
- **AIIMS not in the source table.** The source table lists 20 AIIMS, and all 20 are on the register. Three more appear only in the page's navigation box.
  - **AIIMS Rewari and AIIMS Awantipora: added.** Both official websites answered on 24 December 2026 and show a functioning institute (OPD services, an Executive Director; Awantipora also links a Central Library page). Their libraries have not yet been read, so they carry no score.
  - **AIIMS Darbhanga: not added.** No official website answered on 24 December 2026. The last official status found (PIB, 19 December 2023) says that encumbrance-free land had not been handed over.
  - **Rewari MBBS intake not confirmed.** Secondary reports (March 2026) state that 50 MBBS seats were approved at AIIMS Rewari from 2026-27. This has not been checked against an official notice and is recorded as such.
- **Public and national library bodies.** These were removed in release 3.4, which limited LIBRA India to academic libraries.

## 6. Limits of this check

- Coverage can only be as complete as the official lists. An institution that UGC has not yet listed cannot be detected this way.
- The ministry's own page could not be read directly, so the Institutes of National Importance comparison rests on the public table that follows it.
- Being on the register is not the same as being scored. Of the 747 entries, 423 are scored. The rest carry a stated reason, such as no website in the official list or no library page found.

## 7. Files and tests after revision 4.0.2

- **Updated:** register, corrections log, workbook (all 29 sheets kept), both Word reports, CSV and JSON downloads, and the SHA-256 checksums (48 files, all verified).
- **Tests:** record checks 20 of 20, independent audit 47 of 47, 333 routes without errors, adversarial test with no script execution and no console errors, and no accessibility violations on the new section in either language.
- **Test expectations:** two were updated, and the earlier versions are kept as `.bak402` files: the register count (745 to 747) and the accepted revision identifier (4.0.1 or 4.0.2).
