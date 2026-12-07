# Appendix: full data tables


Rendered by `code/report_appendix.py` from the result files. Case names shortened (Kyiv = Kyiv techno/rave, Ukrainian artists only; Amapiano = control). Empty cell = not applicable / no record. Proportions as fractions.


## A. Artists, identities and features


### A.1 Identity status by case and population

| gold_a | case | candidate | confirmed | not_found |
|---|---|---|---|---|
| False | Amapiano | 4 | 1 | 3 |
| False | Asian Underground | 1 | 14 | 1 |
| False | Kyiv | 8 | 0 | 5 |
| False | Mahraganat | 5 | 0 | 15 |
| False | Neoperreo | 16 | 8 | 10 |
| True | Amapiano | 30 | 32 | 6 |
| True | Asian Underground | 1 | 29 | 0 |
| True | Kyiv | 9 | 25 | 0 |
| True | Mahraganat | 9 | 4 | 6 |
| True | Neoperreo | 12 | 23 | 1 |


### A.2 Duplicate Deezer pages replaced (data/deezer_fixes.csv)

| artist_id | name | old_deezer_id | old_fans | new_deezer_id | new_fans |
|---|---|---|---|---|---|
| AMA-067 | Young Stunna | 415702652 | 82 | 4027440 | 35339 |
| MAH-012 | Mohamed Ramadan | 68459992 | 35 | 7444722 | 516649 |


### A.3 Low-fan Deezer pages checked (results/E1/deezer_low_fans_check.csv)

| artist_id | name | case | deezer_fans | id_status | larger_same_name_page | larger_page_fans | likely_duplicate_page |
|---|---|---|---|---|---|---|---|
| KYI-003 | Bodro | Kyiv | 12 | confirmed |  |  | False |
| KYI-021 | Maryana Klochko | Kyiv | 53 | confirmed |  |  | False |
| KYI-022 | Nastya Vogan | Kyiv | 51 | confirmed | 115061652 | 52 | False |
| KYI-033 | Voin Oruwu | Kyiv | 72 | confirmed | 43950322 | 73 | False |
| KYI-028 | Recid | Kyiv | 35 | confirmed |  |  | False |
| KYI-014 | John Object | Kyiv | 18 | confirmed |  |  | False |
| KYI-032 | Ujif Notfound | Kyiv | 0 | confirmed |  |  | False |
| KYI-023 | Oleksii Podat | Kyiv | 29 | candidate | 159549952 | 30 | False |
| AMA-017 | DJ Tshegu | Amapiano | 85 | not_found | 126032592 | 87 | False |
| AMA-060 | TeepeeMassoxs | Amapiano | 21 | candidate | 230566535 | 23 | False |
| NEO-009 | El Plvybxy | Neoperreo | 58 | candidate | 14612617 | 60 | False |
| NEO-030 | Somadamantina | Neoperreo | 51 | candidate | 12381638 | 52 | False |


### A.4 Feature table, all 278 artists (data/features.parquet)

| artist_id | name | case | gold_a | id_status | has_mbid | has_mb_candidate | has_deezer | has_wikidata | has_itunes | n_mb_tags | n_mb_genres | n_mb_relations | n_mb_aliases | n_wd_statements | n_wiki_langs | lb_n_similar | deezer_fans | lb_listeners | lb_listens | n_tracks | n_itunes_previews | n_dz_previews |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMA-001 | 2Point1 | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 1 | 0 |  |  | 0 | 631 | 44 | 910 | 7 | 7 | 2 |
| AMA-002 | 2wobunnies | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 598 |  |  | 7 | 7 | 3 |
| AMA-003 | Aymos | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 1 |  |  | 1 | 28927 | 162 | 1708 | 7 | 6 | 6 |
| AMA-004 | Babalwa M | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 13474 |  |  | 7 | 6 | 5 |
| AMA-005 | Bassie | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 1152 |  |  | 7 | 6 | 4 |
| AMA-006 | Busta 929 | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 54911 |  |  | 7 | 7 | 7 |
| AMA-007 | Ceeka RSA | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 0 |  |  | 0 | 1471 | 147 | 1350 | 7 | 6 | 6 |
| AMA-008 | Ch'cco | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 7 | 1 |  |  | 0 | 7094 | 83 | 682 | 5 | 2 | 3 |
| AMA-009 | Costa Titch | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 10230 |  |  | 7 | 1 | 7 |
| AMA-010 | Cyfred | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 658 |  |  | 7 | 7 | 3 |
| AMA-011 | Daliwonga | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 0 |  |  | 0 | 34755 | 178 | 1788 | 7 | 5 | 7 |
| AMA-012 | DBN Gogo | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 0 |  |  | 8 | 40387 | 343 | 1830 | 7 | 4 | 7 |
| AMA-013 | De Mthuda | Amapiano | Y | confirmed | Y |  | Y |  | Y | 1 | 1 | 5 | 0 |  |  | 0 | 55133 | 167 | 1780 | 7 | 2 | 7 |
| AMA-014 | DJ Jaivane | Amapiano | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 4002 |  |  | 2 | 2 | 2 |
| AMA-015 | DJ Maphorisa | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 5 | 5 | 19 | 4 | 39 | 7 | 0 | 227531 | 663 | 9147 | 7 | 4 | 7 |
| AMA-016 | DJ Stokie | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 1 | 0 |  |  | 0 | 25795 | 78 | 505 | 5 | 2 | 5 |
| AMA-017 | DJ Tshegu | Amapiano | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 85 |  |  | 5 | 4 | 2 |
| AMA-018 | Dlala Thukzin | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 4 | 3 | 8 | 1 | 17 | 1 | 0 | 12106 | 187 | 3417 | 7 | 7 | 7 |
| AMA-019 | Felo Le Tee | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 0 |  |  | 4 | 30608 | 122 | 832 | 7 | 6 | 7 |
| AMA-020 | Focalistic | Amapiano | Y | confirmed | Y |  | Y |  | Y | 1 | 1 | 11 | 2 |  |  | 0 | 74603 | 213 | 1172 | 7 | 6 | 7 |
| AMA-021 | Gaba Cannal | Amapiano | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| AMA-022 | HarryCane | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 0 | 0 |  |  | 0 | 854 | 16 | 68 | 1 | 1 | 1 |
| AMA-023 | Juls | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 1 | 1 | 20 | 3 | 12 | 2 | 0 | 8100 | 1121 | 11764 | 7 | 4 | 7 |
| AMA-024 | Kabza De Small | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 1 | 1 | 15 | 2 | 31 | 5 | 0 | 226701 | 409 | 5803 | 7 | 7 | 7 |
| AMA-025 | Kamo Mphela | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 16991 |  |  | 7 | 7 | 5 |
| AMA-026 | Kelvin Momo | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 0 |  |  | 0 | 35638 | 248 | 3987 | 7 | 7 | 7 |
| AMA-027 | Khalil Harrison | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 3446 |  |  | 7 | 6 | 7 |
| AMA-028 | King Monada | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 13141 |  |  | 1 | 1 | 1 |
| AMA-029 | KMAT | Amapiano | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 0 |
| AMA-030 | Kwiish SA | Amapiano | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 9410 |  |  | 1 | 1 | 1 |
| AMA-031 | Lady Amar | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 0 | 0 |  |  | 0 | 592 | 55 | 490 | 1 | 1 | 1 |
| AMA-032 | Major League DJz | Amapiano | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 1 |
| AMA-033 | Mas Musiq | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 7 | 0 |  |  | 0 | 43794 | 123 | 1745 | 6 | 5 | 5 |
| AMA-034 | MaWhoo | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 6 | 1 |  |  | 0 | 8319 | 129 | 5058 | 6 | 5 | 6 |
| AMA-035 | Megadrumz | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 1 | 0 |  |  | 0 | 147 | 3 | 5 | 6 | 6 | 1 |
| AMA-036 | Mellow | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 33085 |  |  | 6 | 5 | 6 |
| AMA-037 | MFR Souls | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 10 | 0 |  |  | 0 | 45169 | 109 | 796 | 7 | 7 | 6 |
| AMA-038 | Mr JazziQ | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 71083 |  |  | 6 | 5 | 6 |
| AMA-039 | Mr Pilato | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 0 |  |  | 0 | 775 |  |  | 2 | 2 | 2 |
| AMA-040 | Murumba Pitch | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 5857 |  |  | 6 | 4 | 4 |
| AMA-041 | Myztro | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 10753 |  |  | 6 | 6 | 6 |
| AMA-042 | Ntate Stunna | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 3433 |  |  | 1 | 1 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 7833 |  |  | 6 | 6 | 2 |
| AMA-044 | Oskido | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 27224 |  |  | 6 | 6 | 5 |
| AMA-045 | Pabi Cooper | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 0 |  |  | 0 | 9519 | 55 | 170 | 6 | 6 | 6 |
| AMA-046 | Pcee | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 0 |  |  | 0 | 2310 | 120 | 923 | 6 | 6 | 4 |
| AMA-047 | Royal Musiq | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 1811 |  |  | 6 | 5 | 6 |
| AMA-048 | Sam Deep | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 6131 |  |  | 2 | 1 | 2 |
| AMA-049 | Samthing Soweto | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 1 | 1 | 14 | 0 | 24 | 2 | 1 | 93538 | 348 | 3062 | 6 | 6 | 6 |
| AMA-050 | Scorpion Kings | Amapiano | Y | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| AMA-051 | Scotts Maphuma | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 5803 |  |  | 6 | 4 | 6 |
| AMA-052 | Semi Tee | Amapiano | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 | 0 | 0 |
| AMA-053 | Sfarzo Rtee | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 477 |  |  | 6 | 6 | 5 |
| AMA-054 | Sha Sha | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 52690 |  |  | 6 | 5 | 3 |
| AMA-055 | Shakes | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 1 |  |  | 0 | 2190 | 95 | 647 | 6 | 6 | 6 |
| AMA-056 | Shaunmusiq | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 1629 |  |  | 6 | 5 | 6 |
| AMA-057 | Sho Madjozi | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 71872 |  |  | 6 | 6 | 6 |
| AMA-058 | Soweto's Finest | Amapiano | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 857 |  |  | 2 | 1 | 2 |
| AMA-059 | Stixx | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 2514 |  |  | 3 | 1 | 3 |
| AMA-060 | TeepeeMassoxs | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 21 |  |  | 1 | 1 | 1 |
| AMA-061 | TitoM | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 5 | 0 | 18 | 2 | 0 | 3596 | 310 | 1921 | 2 | 2 | 2 |
| AMA-062 | TNK MusiQ | Amapiano | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 1752 |  |  | 6 | 6 | 2 |
| AMA-063 | Tyler ICU | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 1 |  |  | 0 | 47238 | 253 | 2566 | 6 | 6 | 5 |
| AMA-064 | uLazi | Amapiano | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 438 |  |  | 6 | 5 | 3 |
| AMA-065 | Uncle Waffles | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 10 | 1 | 37 | 7 | 0 | 13083 | 259 | 1885 | 6 | 6 | 6 |
| AMA-066 | Vigro Deep | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 0 |  |  | 0 | 37117 | 144 | 1123 | 6 | 3 | 6 |
| AMA-067 | Young Stunna | Amapiano | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 3 | 0 |  |  | 0 | 35339 | 322 | 1480 | 6 | 4 | 6 |
| AMA-068 | Zee Nxumalo | Amapiano | Y | confirmed | Y |  | Y | Y | Y | 1 | 1 | 5 | 0 | 14 | 6 | 0 | 4084 | 103 | 819 | 6 | 6 | 6 |
| ASI-001 | 4 Hero | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 8 | 6 | 20 | 2 | 49 | 9 | 100 | 6373 | 42458 | 773414 | 1 | 1 | 1 |
| ASI-002 | A. R. Rahman | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 7 | 3 | 77 | 20 | 283 | 62 | 100 | 10460 | 8158 | 155958 | 3 | 1 | 1 |
| ASI-003 | Amar | Asian Underground | Y | confirmed | Y |  |  | Y |  | 0 | 0 | 4 | 0 | 23 | 3 | 47 |  | 4997 | 21952 | 1 | 0 | 0 |
| ASI-004 | Ananda Shankar | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 2 | 2 | 15 | 1 | 51 | 13 | 100 | 20117 | 16657 | 185941 | 8 | 8 | 1 |
| ASI-005 | Apache Indian | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 20 | 2 | 60 | 9 | 46 | 13504 | 9631 | 51162 | 21 | 21 | 1 |
| ASI-006 | Asian Dub Foundation | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 2 | 2 | 48 | 4 | 56 | 24 | 100 | 52675 | 66249 | 2343819 | 46 | 44 | 34 |
| ASI-007 | Badmarsh | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 12 | 11 | 19 | 2 | 100 | 3405 | 20121 | 209694 | 21 | 17 | 7 |
| ASI-008 | Bandish Projekt | Asian Underground | Y | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 291 |  |  | 1 | 0 | 1 |
| ASI-009 | Black Star Liner | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 9 | 7 | 5 | 0 | 15 | 1 | 42 | 342 | 3804 | 31027 | 18 | 18 | 1 |
| ASI-010 | DJ Vix | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 10 | 0 | 18 | 0 | 0 | 644 | 63 | 218 | 1 | 1 | 1 |
| ASI-011 | Dum Dum Project | Asian Underground | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 2 |  |  | 19 | 139 | 1511 | 13536 | 2 | 2 | 1 |
| ASI-012 | Equal I | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 1 | 0 |  |  | 9 |  | 759 | 2971 | 1 | 0 | 0 |
| ASI-013 | Fun-Da-Mental | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 5 | 4 | 21 | 7 | 26 | 3 | 100 | 372 | 4989 | 50871 | 57 | 57 | 4 |
| ASI-014 | Future Soundz of India | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 2 | 0 |  |  | 14 |  | 1283 | 4060 | 1 | 0 | 0 |
| ASI-015 | Jay Sean | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 9 | 8 | 35 | 1 | 108 | 36 | 100 | 503868 | 54458 | 1119447 | 1 | 1 | 1 |
| ASI-016 | Joi | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 1 | 0 | 11 | 1 | 19 | 1 | 100 | 831 | 3726 | 22593 | 6 | 2 | 2 |
| ASI-017 | Juttla | Asian Underground | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 3 | 2 |  |  | 0 |  | 150 | 1018 | 3 | 1 | 0 |
| ASI-018 | Kingsuk Biswas | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 4 | 0 |  |  | 13 |  | 1251 | 3812 | 1 | 0 | 0 |
| ASI-019 | M.I.A. | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 29 | 25 | 87 | 4 | 164 | 50 | 100 | 370006 | 252779 | 11735128 | 1 | 1 | 1 |
| ASI-020 | Mo Magic | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 4 | 0 |  |  | 4 |  | 443 | 1568 | 1 | 0 | 0 |
| ASI-021 | Nitin Sawhney | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 14 | 6 | 33 | 10 | 94 | 9 | 100 | 18986 | 60024 | 1191640 | 28 | 28 | 24 |
| ASI-022 | Osmani Soundz | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 4 | 0 |  |  | 18 |  | 1156 | 3617 | 1 | 0 | 0 |
| ASI-023 | Panjabi MC | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 6 | 3 | 27 | 3 | 72 | 15 | 100 | 13057 | 31766 | 284183 | 17 | 16 | 5 |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 2 | 3 |  |  | 11 |  | 987 | 5333 | 1 | 0 | 0 |
| ASI-025 | Rishi Rich | Asian Underground | Y | confirmed | Y |  | Y |  | Y | 1 | 0 | 3 | 1 |  |  | 2 | 2965 | 1784 | 9480 | 4 | 3 | 1 |
| ASI-026 | State of Bengal | Asian Underground | Y | confirmed | Y |  | Y | Y | Y | 1 | 0 | 9 | 2 | 34 | 4 | 100 | 400 | 5477 | 38956 | 24 | 24 | 10 |
| ASI-027 | Swami | Asian Underground | Y | confirmed | Y |  |  | Y |  | 2 | 1 | 9 | 1 | 17 | 1 | 0 |  | 999 | 5219 | 2 | 0 | 0 |
| ASI-028 | Talvin Singh | Asian Underground | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 0 |  |  | 11 | 5503 | 185 | 443 | 32 | 29 | 23 |
| ASI-029 | TJ Rehmi | Asian Underground | Y | confirmed | Y |  | Y |  | Y | 2 | 1 | 10 | 2 |  |  | 100 | 351 | 5569 | 40967 | 45 | 45 | 2 |
| ASI-030 | Uzma | Asian Underground | Y | confirmed | Y |  |  |  |  | 0 | 0 | 1 | 0 |  |  | 0 |  | 436 | 1589 | 1 | 0 | 0 |
| KYI-001 | Andriy Kostyukov | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 1 | 0 |  |  | 0 |  | 6 | 13 | 3 | 3 | 0 |
| KYI-002 | Biøs | Kyiv | Y | confirmed | Y |  |  |  |  | 0 | 0 | 1 | 0 |  |  | 0 |  | 1 | 2 | 1 | 0 | 0 |
| KYI-003 | Bodro | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 1 | 0 |  |  | 0 | 12 | 4 | 5 | 5 | 3 | 2 |
| KYI-004 | Borys | Kyiv | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 | 0 | 0 |
| KYI-005 | Chaosy | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 1 | 0 |  |  | 0 |  | 2 | 2 | 1 | 1 | 0 |
| KYI-006 | D.Dan | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 7 | 0 |  |  | 2 | 593 | 301 | 1975 | 38 | 37 | 3 |
| KYI-007 | Demian Feriy | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 4 | 0 |  |  | 0 |  | 2 | 5 | 17 | 8 | 0 |
| KYI-008 | Distortion (UA) | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 5 | 0 |  |  | 0 |  | 4 | 27 | 3 | 2 | 0 |
| KYI-009 | DJ Tool | Kyiv | Y | confirmed | Y |  | Y |  | Y | 1 | 1 | 8 | 0 |  |  | 0 | 184 | 5 | 8 | 2 | 2 | 2 |
| KYI-010 | Ezy | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 3 | 0 |  |  | 0 |  | 4 | 23 | 2 | 1 | 0 |
| KYI-011 | Gael | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 11 | 0 |  |  | 0 | 1229 | 796 | 2780 | 10 | 8 | 6 |
| KYI-012 | Hanna Svirska | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 6 | 0 |  |  | 0 |  | 9 | 38 | 7 | 5 | 0 |
| KYI-013 | Incorrect Waves | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 9 | 0 |  |  | 0 |  | 4 | 7 | 12 | 10 | 0 |
| KYI-014 | John Object | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 6 | 1 |  |  | 0 | 18 | 63 | 474 | 3 | 2 | 1 |
| KYI-015 | Julia Govor | Kyiv | Y | confirmed | Y |  |  |  | Y | 1 | 1 | 14 | 0 |  |  | 0 |  | 86 | 202 | 22 | 21 | 0 |
| KYI-016 | Katarina Gryvul | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 0 |  |  | 0 | 104 | 61 | 696 | 2 | 2 | 1 |
| KYI-017 | Koloah | Kyiv | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 0 |
| KYI-018 | Lectromagnetique | Kyiv | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 0 |
| KYI-019 | Lostlojic | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 6 | 0 |  |  | 12 |  | 772 | 2612 | 15 | 14 | 0 |
| KYI-020 | Louwave | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 5 | 0 |  |  | 0 |  | 8 | 26 | 8 | 8 | 0 |
| KYI-021 | Maryana Klochko | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 1 |  |  | 0 | 53 | 34 | 176 | 14 | 14 | 2 |
| KYI-022 | Nastya Vogan | Kyiv | Y | confirmed | Y |  | Y |  | Y | 1 | 1 | 5 | 0 |  |  | 0 | 51 | 9 | 49 | 6 | 5 | 3 |
| KYI-023 | Oleksii Podat | Kyiv | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 29 |  |  | 1 | 1 | 1 |
| KYI-024 | Omon Breaker | Kyiv | Y | confirmed | Y |  |  |  | Y | 0 | 0 | 8 | 0 |  |  | 0 |  | 43 | 179 | 17 | 16 | 0 |
| KYI-025 | Poly Chain | Kyiv | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 41 | 41 | 0 |
| KYI-026 | Potreba | Kyiv | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 0 |
| KYI-027 | Radiant Futur | Kyiv | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 2 | 1 | 0 |
| KYI-028 | Recid | Kyiv | Y | confirmed | Y |  | Y |  | Y | 1 | 1 | 5 | 0 |  |  | 0 | 35 | 10 | 31 | 11 | 11 | 1 |
| KYI-029 | Spekulant | Kyiv | Y | confirmed | Y |  |  |  |  | 0 | 0 | 1 | 0 |  |  | 0 |  |  |  | 2 | 0 | 0 |
| KYI-030 | Stanislav Tolkachev | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 7 | 0 |  |  | 25 | 511 | 428 | 3126 | 40 | 39 | 2 |
| KYI-031 | Tofudj | Kyiv | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 25 | 24 | 0 |
| KYI-032 | Ujif Notfound | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 0 |  |  | 0 | 0 | 19 | 597 | 25 | 18 | 1 |
| KYI-033 | Voin Oruwu | Kyiv | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 7 | 0 |  |  | 0 | 72 | 26 | 331 | 9 | 8 | 3 |
| KYI-034 | Wulffius | Kyiv | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| MAH-001 | 3enba | Mahraganat | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 1 |
| MAH-002 | Abyusif | Mahraganat | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 174446 |  |  | 2 | 2 | 2 |
| MAH-003 | Amr Haha | Mahraganat | Y | not_found |  |  |  |  | Y |  |  |  |  |  |  |  |  |  |  | 3 | 3 | 0 |
| MAH-004 | DJ Figo | Mahraganat | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 | 0 | 0 |
| MAH-005 | DJ Totti | Mahraganat | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 23419 |  |  | 39 | 36 | 5 |
| MAH-006 | El Dakhlaweya | Mahraganat | Y | not_found |  |  |  |  | Y |  |  |  |  |  |  |  |  |  |  | 57 | 56 | 0 |
| MAH-007 | El Madfaagya | Mahraganat | Y | not_found |  |  |  |  | Y |  |  |  |  |  |  |  |  |  |  | 6 | 1 | 0 |
| MAH-008 | El Sawareekh | Mahraganat | Y | not_found |  |  | Y |  | Y |  |  |  |  |  |  |  | 89401 |  |  | 57 | 56 | 4 |
| MAH-009 | Filo | Mahraganat | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| MAH-010 | Hamo Bika | Mahraganat | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 503350 |  |  | 57 | 54 | 5 |
| MAH-011 | Hassan Shakosh | Mahraganat | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 5 | 2 |  |  | 0 | 318302 | 109 | 416 | 7 | 6 | 6 |
| MAH-012 | Mohamed Ramadan | Mahraganat | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 14 | 1 | 49 | 16 | 1 | 516649 | 381 | 3090 | 43 | 43 | 3 |
| MAH-013 | Oka | Mahraganat | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| MAH-014 | Oka W Ortega | Mahraganat | Y | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 | 0 | 0 |
| MAH-015 | Omar Kamal | Mahraganat | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 1 |  |  | 0 | 153509 | 108 | 414 | 6 | 3 | 2 |
| MAH-016 | Ortega | Mahraganat | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| MAH-017 | Rozzma | Mahraganat | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 0 |
| MAH-018 | Sadat | Mahraganat | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 7 | 0 | 0 |
| MAH-019 | Wegz | Mahraganat | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 7 | 0 |  |  | 0 | 3045 | 261 | 4110 | 57 | 49 | 13 |
| NEO-001 | Arca | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 33 | 20 | 55 | 5 | 120 | 26 | 100 | 44789 | 8695 | 510967 | 16 | 14 | 16 |
| NEO-002 | Bad Gyal | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 4 | 4 | 27 | 1 | 94 | 19 | 72 | 107259 | 2374 | 86943 | 16 | 11 | 16 |
| NEO-003 | Bellakath | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 2 | 1 | 9 | 0 | 45 | 2 | 0 | 30997 | 644 | 8475 | 16 | 10 | 9 |
| NEO-004 | Charly Gynn | Neoperreo | Y | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 225 |  |  | 6 | 0 | 6 |
| NEO-005 | cherry chola | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 6 | 0 |  |  | 0 | 109 | 401 | 3500 | 15 | 15 | 7 |
| NEO-006 | Chico Sonido | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 0 |  |  | 4 | 432 | 165 | 2490 | 16 | 15 | 7 |
| NEO-007 | Dinamarca | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 13 | 0 |  |  | 23 | 1712 | 994 | 13637 | 16 | 15 | 16 |
| NEO-008 | DJ Sustancia | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 0 |  |  | 2 | 104 | 93 | 548 | 8 | 2 | 6 |
| NEO-009 | El Plvybxy | Neoperreo | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 58 |  |  | 4 | 3 | 3 |
| NEO-010 | Florentino | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 8 | 1 |  |  | 1 | 508 | 347 | 1802 | 16 | 12 | 8 |
| NEO-011 | Isabella Lovestory | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 18 | 1 | 33 | 4 | 100 | 3817 | 2050 | 51028 | 16 | 9 | 16 |
| NEO-012 | Jace Kimura | Neoperreo | Y | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| NEO-013 | Jamez Manuel | Neoperreo | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| NEO-014 | Kelman Duran | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 12 | 0 | 10 | 2 | 4 | 311 | 274 | 2959 | 16 | 12 | 10 |
| NEO-015 | Khaled | Neoperreo | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| NEO-016 | King Doudou | Neoperreo | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 1562 |  |  | 16 | 7 | 15 |
| NEO-017 | La Favi | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 14 | 14 | 4 | 0 |  |  | 11 | 838 | 343 | 6569 | 16 | 15 | 7 |
| NEO-018 | La Goony Chonga | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 0 | 0 | 13 | 0 | 21 | 4 | 23 | 2000 | 439 | 3585 | 7 | 4 | 3 |
| NEO-019 | La Zowi | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 11 | 0 |  |  | 57 | 6476 | 843 | 14564 | 16 | 3 | 16 |
| NEO-020 | lila sky | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 1 | 0 |  |  | 0 | 158 | 20 | 79 | 10 | 10 | 8 |
| NEO-021 | Lizz | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 10 | 0 |  |  | 0 | 802 | 113 | 1063 | 14 | 7 | 10 |
| NEO-022 | MC Buzz | Neoperreo | Y | candidate |  | Y |  |  | Y |  |  |  |  |  |  |  |  |  |  | 1 | 1 | 0 |
| NEO-023 | Ms Nina | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 3 | 3 | 7 | 0 |  |  | 100 | 857 | 793 | 13799 | 15 | 4 | 15 |
| NEO-024 | Paul Marmota | Neoperreo | Y | candidate |  | Y | Y |  | Y |  |  |  |  |  |  |  | 695 |  |  | 15 | 13 | 6 |
| NEO-025 | Rosa Perreo | Neoperreo | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| NEO-026 | Rosa Pistola | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 8 | 5 | 15 | 0 |  |  | 0 | 643 | 63 | 323 | 15 | 13 | 13 |
| NEO-027 | Sasha Sathya | Neoperreo | Y | confirmed | Y |  | Y |  |  | 0 | 0 | 6 | 0 |  |  | 1 | 153 | 77 | 811 | 5 | 0 | 5 |
| NEO-028 | Sassyggirl | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 2 | 0 |  |  | 0 | 186 | 91 | 827 | 10 | 4 | 7 |
| NEO-029 | Six Sex | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 3 | 3 | 17 | 2 | 25 | 2 | 5 | 3053 | 1009 | 28413 | 15 | 3 | 15 |
| NEO-030 | Somadamantina | Neoperreo | Y | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 51 |  |  | 2 | 0 | 2 |
| NEO-031 | Taichu | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 16 | 13 | 23 | 4 |  |  | 0 | 3825 | 1760 | 23483 | 2 | 2 | 2 |
| NEO-032 | Talisto | Neoperreo | Y | confirmed | Y |  | Y |  | Y | 0 | 0 | 4 | 0 |  |  | 5 | 621 | 125 | 1092 | 4 | 4 | 4 |
| NEO-033 | TECH GRL | Neoperreo | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 | 0 | 0 |
| NEO-034 | Tomasa del Real | Neoperreo | Y | confirmed | Y |  | Y | Y | Y | 7 | 4 | 15 | 1 | 24 | 4 | 41 | 3106 | 426 | 6519 | 15 | 6 | 15 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 | 0 | 0 |
| NEO-036 | Yung Beef | Neoperreo | Y | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 | 0 | 0 |
| AMA-X01 | Blacko SA | Amapiano |  | not_found |  |  | Y |  |  |  |  |  |  |  |  |  | 84 |  |  | <NA> | <NA> | <NA> |
| AMA-X02 | DJ Stoks | Amapiano |  | not_found |  |  | Y |  |  |  |  |  |  |  |  |  | 158 |  |  | <NA> | <NA> | <NA> |
| AMA-X03 | Enny Man Da Guitar | Amapiano |  | not_found |  |  | Y |  |  |  |  |  |  |  |  |  | 99 |  |  | <NA> | <NA> | <NA> |
| AMA-X04 | Khathapillar | Amapiano |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 38 |  |  | <NA> | <NA> | <NA> |
| AMA-X05 | Mariechan | Amapiano |  | confirmed | Y |  | Y |  |  | 0 | 0 | 0 | 0 |  |  | 0 | 242 | 3 | 4 | <NA> | <NA> | <NA> |
| AMA-X06 | SLY. | Amapiano |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| AMA-X07 | The Therapist | Amapiano |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 190 |  |  | <NA> | <NA> | <NA> |
| AMA-X08 | Vetkuk | Amapiano |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 503 |  |  | <NA> | <NA> | <NA> |
| ASI-X01 | Bhangra Knights | Asian Underground |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| ASI-X02 | Cornershop | Asian Underground |  | confirmed | Y |  | Y | Y |  | 10 | 1 | 64 | 4 | 48 | 13 | 100 | 7679 | 58890 | 694628 | <NA> | <NA> | <NA> |
| ASI-X03 | James Asher | Asian Underground |  | confirmed | Y |  | Y | Y |  | 1 | 1 | 13 | 0 | 31 | 0 | 70 | 885 | 5217 | 45771 | <NA> | <NA> | <NA> |
| ASI-X04 | Kwanzaa Posse | Asian Underground |  | confirmed | Y |  | Y |  |  | 0 | 0 | 4 | 1 |  |  | 0 | 68 | 310 | 1180 | <NA> | <NA> | <NA> |
| ASI-X05 | Lelonek | Asian Underground |  | confirmed | Y |  |  |  |  | 0 | 0 | 5 | 0 |  |  | 11 |  | 1117 | 3749 | <NA> | <NA> | <NA> |
| ASI-X06 | Maad Ethics | Asian Underground |  | confirmed | Y |  |  |  |  | 0 | 0 | 0 | 0 |  |  | 0 |  | 43 | 95 | <NA> | <NA> | <NA> |
| ASI-X07 | Marco Polo Cecere | Asian Underground |  | confirmed | Y |  | Y |  |  | 0 | 0 | 1 | 0 |  |  | 0 | 11 | 47 | 234 | <NA> | <NA> | <NA> |
| ASI-X08 | Mykel Angel | Asian Underground |  | confirmed | Y |  |  |  |  | 0 | 0 | 1 | 0 |  |  | 0 |  | 441 | 1737 | <NA> | <NA> | <NA> |
| ASI-X09 | Orchestral World Groove | Asian Underground |  | confirmed | Y |  |  |  |  | 0 | 0 | 3 | 0 |  |  | 11 |  | 393 | 1131 | <NA> | <NA> | <NA> |
| ASI-X10 | Shazia Manzoor | Asian Underground |  | confirmed | Y |  | Y | Y |  | 0 | 0 | 8 | 1 | 25 | 9 | 0 | 949 | 319 | 1251 | <NA> | <NA> | <NA> |
| ASI-X11 | ShivaNova | Asian Underground |  | confirmed | Y |  |  |  |  | 1 | 0 | 2 | 0 |  |  | 9 |  | 228 | 592 | <NA> | <NA> | <NA> |
| ASI-X12 | Sister India | Asian Underground |  | confirmed | Y |  |  |  |  | 0 | 0 | 2 | 1 |  |  | 9 |  | 274 | 877 | <NA> | <NA> | <NA> |
| ASI-X13 | The Milky Bar Kid | Asian Underground |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| ASI-X14 | Trellis | Asian Underground |  | confirmed | Y |  |  |  |  | 0 | 0 | 1 | 0 |  |  | 0 |  | 132 | 464 | <NA> | <NA> | <NA> |
| ASI-X15 | Viragi | Asian Underground |  | confirmed | Y |  | Y |  |  | 0 | 0 | 1 | 0 |  |  | 10 | 36 | 349 | 1249 | <NA> | <NA> | <NA> |
| ASI-X16 | Zeb | Asian Underground |  | confirmed | Y |  | Y |  |  | 1 | 1 | 17 | 0 |  |  | 100 | 560 | 10693 | 68049 | <NA> | <NA> | <NA> |
| KYI-X01 | Alex Schultz | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X02 | Bakunn | Kyiv |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X03 | Danilenko | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X04 | E03 | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X05 | Genetica | Kyiv |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 20 |  |  | <NA> | <NA> | <NA> |
| KYI-X06 | Gulaev | Kyiv |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X07 | Hatroneli (Mitya Ostudinov) | Kyiv |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X08 | Ostap Oleksyn | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X09 | Pogulyay | Kyiv |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X10 | Raavel | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X11 | Sider | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X12 | Vitalii Shevchenko | Kyiv |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| KYI-X13 | Алексей Быстрый | Kyiv |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X01 | Abosahar | Mahraganat |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X02 | ABW ALshW8 - FRSKA - ASTRIW - KABW TWZI3 ABW ALshW8 | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X03 | Awad El Doukhy | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X04 | Benzima | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X05 | Bonbony | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X06 | El Mokh | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X07 | Fiftyano Beats | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X08 | Hantbaks | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X09 | Hoda Nasser | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X10 | Khaled Maykal | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X11 | Liqid | Mahraganat |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X12 | Mafia El Avatar02 | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X13 | Monika X Umi | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X14 | Muqata'a | Mahraganat |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X15 | Ngom | Mahraganat |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X16 | Org Osama El Soger | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X17 | Ramy Blazin | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X18 | Team Matbaa | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X19 | The Synaptik | Mahraganat |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| MAH-X20 | حسن البرنس | Mahraganat |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X01 | Babydoll | Neoperreo |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 406 |  |  | <NA> | <NA> | <NA> |
| NEO-X02 | Bruno LC | Neoperreo |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 5972 |  |  | <NA> | <NA> | <NA> |
| NEO-X03 | Caleb Calloway | Neoperreo |  | confirmed | Y |  | Y |  |  | 1 | 1 | 11 | 0 |  |  | 2 | 850 | 278 | 3899 | <NA> | <NA> | <NA> |
| NEO-X04 | Cloroformo | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X05 | Coral Casino | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X06 | Damelove | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X07 | Deprerreo | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X08 | El Jordan 23 | Neoperreo |  | confirmed | Y |  | Y |  |  | 0 | 0 | 1 | 0 |  |  | 0 | 25188 | 130 | 708 | <NA> | <NA> | <NA> |
| NEO-X09 | Esa Mi Pau | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X10 | Eurowitch | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X11 | Future Angel | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X12 | Jhon Tara | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X13 | Jossie A | Neoperreo |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 792 |  |  | <NA> | <NA> | <NA> |
| NEO-X14 | K.HOLE KARDASHIAN PACK | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X15 | Kelvin T | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X16 | Kinder Malo | Neoperreo |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 13022 |  |  | <NA> | <NA> | <NA> |
| NEO-X17 | La Albany | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X18 | La Cebolla | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X19 | Las Sucias | Neoperreo |  | confirmed | Y |  |  |  |  | 0 | 0 | 6 | 0 |  |  | 0 |  | 9 | 151 | <NA> | <NA> | <NA> |
| NEO-X20 | Machetero | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X21 | Maldy | Neoperreo |  | confirmed | Y |  | Y | Y |  | 3 | 2 | 13 | 1 | 34 | 0 | 10 | 8873 | 469 | 3652 | <NA> | <NA> | <NA> |
| NEO-X22 | NATTI NATASHA | Neoperreo |  | confirmed | Y |  | Y | Y |  | 4 | 3 | 24 | 1 | 80 | 26 | 100 | 1134 | 4777 | 61296 | <NA> | <NA> | <NA> |
| NEO-X23 | Pieri | Neoperreo |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 36 |  |  | <NA> | <NA> | <NA> |
| NEO-X24 | RASTRI | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X25 | Rattlesnakke | Neoperreo |  | candidate |  | Y | Y |  |  |  |  |  |  |  |  |  | 39 |  |  | <NA> | <NA> | <NA> |
| NEO-X26 | Santa Muerte | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X27 | Sara Hebe | Neoperreo |  | confirmed | Y |  | Y | Y |  | 0 | 0 | 14 | 0 | 40 | 8 | 56 | 6447 | 507 | 24017 | <NA> | <NA> | <NA> |
| NEO-X28 | Standly | Neoperreo |  | confirmed | Y |  | Y | Y |  | 0 | 0 | 9 | 1 | 19 | 2 | 0 | 20158 | 358 | 2838 | <NA> | <NA> | <NA> |
| NEO-X29 | Stripclab | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X30 | Sylvia | Neoperreo |  | candidate |  | Y |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X31 | Sückie | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X32 | Tengo Flow | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X33 | York Delhampa | Neoperreo |  | not_found |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | <NA> | <NA> | <NA> |
| NEO-X34 | Young Miko | Neoperreo |  | confirmed | Y |  | Y | Y |  | 6 | 5 | 41 | 2 | 106 | 15 | 0 | 137699 | 4912 | 100510 | <NA> | <NA> | <NA> |


## B. Gold-B (LLM panel)


### B.1 Evidence fetch log: every evidence URL (results/gold_b/evidence_fetch_log.csv)

HTTP status counts: {200: 112, 404: 8, 403: 7, -1: 4, 429: 2, 410: 1} of 134 URLs.

| url | status | bytes |
|---|---|---|
| https://m.scenenoise.com/New-Music/dina-el-wedidi-and-dj-totti-deliver-unexpected-hit-with-new-music-video-ya-badr | -1 | 355 |
| https://mail.45worlds.com/cdalbum/cd/caste32cd | -1 | 310 |
| https://new-east-archive.org/features/show/9345/new-east-100-wullfius-visual-art-music-yalta | -1 | 385 |
| https://www | -1 | 248 |
| https://afrocritik.com/uncle-waffles-royal-musiq-4-da-streets-review/ | 200 | 244741 |
| https://boilerroom.tv/article/welcome-to-neoperreo-reggaetons-dark-twisted-fantasy | 200 | 526486 |
| https://briefly.co.za/entertainment/celebrities/213950-uncle-waffles-spotlight-pcee-breaks-silence-amapiano-exploitation | 200 | 201514 |
| https://briefly.co.za/entertainment/celebrities/217720-amapiano-vocalist-mawhoo-drop-song-bengicela-friday-sa-reacts-t-wait-chomi | 200 | 200981 |
| https://briefly.co.za/entertainment/celebrities/219110-scotts-maphuma-drops-catchy-afrikaans-freestyle-amapiano-beat/ | 200 | 203269 |
| https://briefly.co.za/people/213068-dancing-costa-titch-streets-los-angeles-sa-dancer-pops-amapiano-la | 200 | 200425 |
| https://cairoscene.com/Noise/Mahraganat-Stars-El-Sawareekh-Set-to-Join-Wegz-Tour-in-London | 200 | 54090 |
| https://capitalfm.africa/biri-marung-hitmaker-mr-pilato-unveils-new-sizzling-single-telephone/ | 200 | 148490 |
| https://cs.uwaterloo.ca/~dtompkin/music/disc/ROUGHGDE_ASU.html | 200 | 12467 |
| https://daily.bandcamp.com/lists/neoperreo-list | 200 | 421218 |
| https://donttakefake.com/en/check-out-oleksii-podat-s-live-performance-in-druzhkivka | 200 | 506586 |
| https://donttakefake.com/en/koloah-you-have-to-be-a-romantic-to-create-something-cool | 200 | 752578 |
| https://dotheastralplane.com/2014/07/18/cairo-liberation-front-mix-for-the-astra | 200 | 104698 |
| https://en.wikipedia.org/wiki/Asian_Underground | 200 | 131379 |
| https://en.wikipedia.org/wiki/Bandish_Projekt | 200 | 110072 |
| https://en.wikipedia.org/wiki/Mahraganat | 200 | 169582 |
| https://en.wikipedia.org/wiki/Neoperreo | 200 | 259943 |
| https://en.wikipedia.org/wiki/Rishi_Rich | 200 | 163276 |
| https://gagasiworld.co.za/lady-amar-releases-her-new-single-emuva-after-hamba-juba-success/ | 200 | 97730 |
| https://grayarea.co/magazine/dive-into-amapiano-with-these-15-essential-tracks | 200 | 236692 |
| https://gulfnews.com/world/mena/egypt-cracks-down-on-new-mahraganat-trap-style-music-deeming-it-too-racy-1.1582025651571 | 200 | 1669626 |
| https://hmc.chartmetric.com/neoperreo-underground-reggaeton-movement/ | 200 | 98439 |
| https://igloomag.com/tag/lectromagnetique | 200 | 140040 |
| https://last.fm/music/Various+Artists/100Copies+Mahraganaat+2015 | 200 | 453300 |
| https://mixmag.net/read/standard-deviation-v-a-compilation-intermission-news | 200 | 75572 |
| https://mmegi.bw/lifestyle/harrycane-latimmy-drop-amapiano-ep/news | 200 | 387066 |
| https://musicinafrica.net/node/111988 | 200 | 392275 |
| https://okayafrica.com/amp/amapiano-songs-music-best-2659749374 | 200 | 148337 |
| https://old.afropop.org/articles/mahraganat-the-establishment-of-a-genre | 200 | 43691 |
| https://pan-african-music.com/en/rozzma-hout/ | 200 | 100420 |
| https://pan-african-music.com/en/vigro-deep-amapianos-big-picture/ | 200 | 118419 |
| https://popmatters.com/various-swaraj-2496140479.html | 200 | 252553 |
| https://pretorianews.co.za/entertainment/music/local/2024-12-20-scotts-maphuma-the-next-big-thing-in-amapiano-music/ | 200 | 105285 |
| https://puretool.bandcamp.com/album/srez | 200 | 219554 |
| https://ra.co/news/76909 | 200 | 244650 |
| https://ra.co/news/78155 | 200 | 236079 |
| https://remezcla.com/lists/music/15-neo-perreo-artists/ | 200 | 267139 |
| https://remezcla.com/music/rosa-perreos-cabrona-virus-comp-brings-a-much-needed-energy/ | 200 | 129443 |
| https://scenenoise.com/Features/meet-pharoah-masked-mystery-rave-bass-producer-rozzma | 200 | 58451 |
| https://scenenoise.com/New-Music/Egypt-s-3enba-Lil-Baba-Collaborate-for-Surprise-Release-Bata | 200 | 54196 |
| https://scenenow.com/buzz/mahraganat-singer-omar-kamal-suspended-by-musicians-syndicate | 200 | 73628 |
| https://serato.com/playlists/id:12267595/neoperreo-vol-1 | 200 | 50845 |
| https://soundcloud.com/stories/post/neoperreo-playlist | 200 | 415607 |
| https://standard-deviation.bandcamp.com/album/vertex | 200 | 331336 |
| https://standard-deviation.bandcamp.com/track/son | 200 | 212043 |
| https://sundaytribune.co.za/news/2026-01-02-amapiano-star-mawhoo-targeted-in-alleged-racial-attack-misses-major-sun-city-new-years-eve-gig/ | 200 | 97841 |
| https://thebeat1036.com/inside-amapiano-with-cyfred-taking-south-africas-sound-global | 200 | 166620 |
| https://themercury.co.za/entertainment/celebrity-news/2025-04-15-pcee-sounds-the-alarm-amapianos-exploitation-exposed-is-he-ready-to-walk-away/ | 200 | 120758 |
| https://thenationalnews.com/arts-culture/music-stage/2023/01/03/why-mohamed-ramadans-music-videos-are-so-successful | 200 | 814514 |
| https://thepartae.com/kyiv-based-producer-cxema-resident-voin-oruwu-lands-nechto | 200 | 161027 |
| https://thepost.co.za/entertainment/music/local/2021-11-30-3-producers-and-djs-who-are-taking-amapiano-to-the-world | 200 | 95460 |
| https://thequietus.com/?p=13317 | 200 | 261901 |
| https://theyanos.co.za/2021/05/oscar-mbo-responds-to-sizwe-dhlomos-top-3-amapiano-producers | 200 | 158341 |
| https://theyanos.co.za/2023/02/5-things-you-should-know-about-kmat-dj | 200 | 157330 |
| https://theyanos.co.za/2023/04/5-things-you-should-know-about-lady-amar | 200 | 158649 |
| https://theyanos.co.za/2023/08/5-things-you-probably-didnt-know-about-amapiano-star-sfarzo-rtee | 200 | 159503 |
| https://theyanos.co.za/2023/08/5-things-you-probably-didnt-know-about-cyfred | 200 | 158635 |
| https://theyanos.co.za/2023/08/latimmy-and-harrycane-drop-much-anticipated-amapiano-ep | 200 | 157829 |
| https://theyanos.co.za/2023/08/ulazi-opens-up-about-hit-song-ulazi-by-jazziq-which-was-named-after-him | 200 | 159665 |
| https://theyanos.co.za/2023/09/megadrumz-lady-dus-single-tjina-dominates-tik-tok-dance-challenges | 200 | 159948 |
| https://theyanos.co.za/2024/03/stixx-sets-the-stage-2024-promises-monumental-success-for-the-rising-amapiano-sensation | 200 | 159959 |
| https://theyanos.co.za/2024/10/tnk-musiq-unveils-tracklist-for-upcoming-album-ask-receive-2 | 200 | 159122 |
| https://theyanos.co.za/2024/11/dj-tshegu-to-headline-afro-nations-amapiano-stage-in-europe | 200 | 160907 |
| https://theyanos.co.za/2024/11/mr-pilato-release-highly-anticipated-single-biri-marung-ft-ego-slimflow-tebogo-g-mashego-sje-konka-focalistic-dj-maphorisa-scotts-maphuma | 200 | 162913 |
| https://theyanos.co.za/2025/02/shaunmusiq-myztro-unveil-tracklist-for-upcoming-ep-yini-ngathi | 200 | 161037 |
| https://www.afroconex.online/post/tom-london-of-soweto-s-finest-talks-isbhujwa-and-it-s-influence-on-amapiano | 200 | 930235 |
| https://www.ajnet.me/politics/2018/9/30/انتصار-بطعم-الهزيمة-أغاني-المهرجانات | 200 | 481300 |
| https://www.billboard.com/?p=8494059 | 200 | 1028030 |
| https://www.deejay.de/nastya+vogan | 200 | 169844 |
| https://www.forcedexposure.com/CATALOG/CASTE.037CD.html | 200 | 22120 |
| https://www.grammy.com/news/ms-ninas-debut-mixtape-album-you-can-cry-dance/ | 200 | 118904 |
| https://www.hypebot.com/neoperreo-deconstruction-the-future-of-latin-urban-music-beyond-reggaeton/ | 200 | 173296 |
| https://www.intomore.com/culture/escandalo-brings-the-latinx-neoperreo-wave-to-los-angeles/ | 200 | 133339 |
| https://www.madamasr.com/en/?p=777 | 200 | 125063 |
| https://www.musicinafrica.net/node/259204 | 200 | 394506 |
| https://www.musicinafrica.net/node/288623 | 200 | 382481 |
| https://www.musicinafrica.net/node/312242 | 200 | 391413 |
| https://www.musicinafrica.net/node/358112 | 200 | 386997 |
| https://www.new-east-archive.org/features/show/10606/whatsapp:/send | 200 | 76564 |
| https://www.news24.com/drum/celebs/amapiano-djs-stokie-and-jaivane-on-how-they-pioneered-the-sound-20191101 | 200 | 134462 |
| https://www.newtimes.co.rw/article/36369/entertainment/music/amapiano-takes-kigali-five-south-african-acts-to-watch-this-summer/amp | 200 | 72807 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-10th-august-2026 | 200 | 147241 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-15th-june-2026 | 200 | 146632 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-18th-may-2026 | 200 | 148141 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-20th-april-2026 | 200 | 156457 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-23rd-february-2026 | 200 | 152537 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-3rd-november-2025 | 200 | 153737 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-5th-october-2026 | 200 | 141702 |
| https://www.nts.live/mobile/shows/cxema/episodes/cxema-6th-october-2025 | 200 | 136116 |
| https://www.nts.live/mobile/shows/ma3azef/episodes/ma3azef-1st-july2017 | 200 | 167099 |
| https://www.nts.live/shows/cxema/episodes/cxema-4th-november-2024 | 200 | 157308 |
| https://www.nts.live/shows/guests/episodes/cxema-13th-december-2019 | 200 | 136528 |
| https://www.okayafrica.com/amapiano-songs-2024-so-far/ | 200 | 154458 |
| https://www.okayafrica.com/the-10-best-amapiano-songs-of-2019/155496 | 200 | 146763 |
| https://www.okayafrica.com/the-top-amapiano-songs-to-stream-right-now-october-2025-edition/1415813 | 200 | 152929 |
| https://www.okayafrica.com/vigro-deeps-experimental-strain-of-amapiano-is-boundless/187628 | 200 | 148409 |
| https://www.pressreader.com/south-africa/mail-guardian/20220916/281908776995043 | 200 | 10135 |
| https://www.pressreader.com/uae/forbes-middle-east/20210401/282484301580171 | 200 | 10135 |
| https://www.set79.com/tracklist/soundcloud.com/wah6ah/mahraganat-podcast | 200 | 352469 |
| https://www.slate.fr/story/238531/comment-wegz-redefini-musique-egypte-rap-rappeur-ahmed-ali-jeunesse-espoir | 200 | 84682 |
| https://www.sowetan.co.za/s-mag/culture/2023-02-03-future-looks-luminous-for-rising-kmat/ | 200 | 219217 |
| https://www.sowetan.co.za/s-mag/culture/2023-12-07-megadrumz-happy-to-see-fans-dancing-to-their-beat/ | 200 | 454067 |
| https://www.sowetan.co.za/s-mag/culture/2026-02-05-dj-tshegu-to-rock-south-koreans-next-week/ | 200 | 435595 |
| https://www.sowetanlive.co.za/s-mag/2019-07-17-amapiano-why-this-township-sound-is-here-to-stay/ | 200 | 440919 |
| https://www.sowetanlive.co.za/s-mag/culture/2023-11-22-2point1-amapiano-duo-say-winning-two-samas-is-surreal/ | 200 | 456820 |
| https://www.the-star.co.ke/news/2023-03-13-fans-mourn-amapiano-star-costa-titch | 200 | 218566 |
| https://www.thefader.com/2012/10/16/cairo-something-new | 200 | 59689 |
| https://www.thefader.com/2016/08/16/tomasa-del-real-interview-tamos-redy-video | 200 | 92752 |
| https://www.thefader.com/2018/08/23/neoperreo-interview-tomasa-del-real-ms-nina-rip-txny-chaboi-el-licenciado | 200 | 94280 |
| https://www.timeout.com/newyork/nightlife/rosa-perreo-pride-digital-dance-party | 200 | 149534 |
| https://www.timeslive.co.za/tshisa-live/tshisa-live/2025-07-31-dj-jaivane-vows-to-pay-royalties-owed-to-artists-ngisayo-bhadala-amajitaa/ | 200 | 218605 |
| https://www.vice.com/en/article/vice-spotlight-cherry-cholas-fantasy-world/ | 200 | 380358 |
| https://de.ra.co/dj/potreba | 403 | 768 |
| https://edm.com/features/10-amapiano-djs-you-need-to-have-on-your-radar/ | 403 | 5896 |
| https://pen.org/?p=182708 | 403 | 5727 |
| https://www.arabnews.pk/node/1629396 | 403 | 5960 |
| https://www.mdzol.com/tendencias/conoce-mas-bellakath-la-chica-hot-del-perreo-n1061523 | 403 | 31 |
| https://www.newarab.com/news/milk-dates-singer-swaps-alcoholhash-lyric-saudi-gig | 403 | 457 |
| https://www.redbull.com/za-en/KwiishSA-Rings-the-Gong | 403 | 418 |
| https://bhejafryrecords.bandcamp.com/album/bandish-projekt-ab-na-jagao-feat-vidh | 404 | 49534 |
| https://donttakefake.com/en/check-out-the-new-compilation-album-by-ukrainian-lab | 404 | 185052 |
| https://grayarea.co/academy/city-beats-kyiv | 404 | 29784 |
| https://music.apple.com/ae/playlist/mahraganat-selected-by-amina-kaabi/pl.3ad785 | 404 | 2751 |
| https://www.hypebot.com/neoperreo-deconstruction-the-future-of-latin-urban-music | 404 | 123274 |
| https://www.kexp.org/read/2014/5/21/siff-2014-face | 404 | 179 |
| https://www.nts.live/mobile/shows/neoperreo-radio/episodes/neoperreo-w-dj-sustan | 404 | 62158 |
| https://www.nts.live/mobile/shows/neoperreo-radio/episodes/neoperreo-w-tech-grl- | 404 | 62158 |
| https://cavac.at/cavacopedia/Mahraganat | 410 | 75 |
| https://hyphenmagazine.com/node/58699 | 429 | 25207 |
| https://uk.rarevinyl.com/fr/products/talvin-singh-soundz-of-the-asian-undergroun | 429 | 18 |


### B.2 Status per artist group

| gold_a | case | n | with_evidence_page | uncertain | labelled | with_scene_label | gold_labels_total | gold_labels_mean |
|---|---|---|---|---|---|---|---|---|
| False | Amapiano | 8 | 2 | 7 | 1 | 0 | 1 | 0.125 |
| False | Asian Underground | 16 | 7 | 10 | 6 | 6 | 11 | 0.688 |
| False | Kyiv | 13 | 11 | 4 | 9 | 0 | 16 | 1.231 |
| False | Mahraganat | 20 | 15 | 11 | 9 | 1 | 9 | 0.450 |
| False | Neoperreo | 34 | 14 | 20 | 14 | 13 | 24 | 0.706 |
| True | Amapiano | 68 | 68 | 0 | 68 | 12 | 117 | 1.721 |
| True | Asian Underground | 30 | 27 | 4 | 26 | 23 | 83 | 2.767 |
| True | Kyiv | 34 | 34 | 19 | 15 | 5 | 45 | 1.324 |
| True | Mahraganat | 19 | 19 | 1 | 18 | 11 | 33 | 1.737 |
| True | Neoperreo | 36 | 36 | 0 | 36 | 35 | 110 | 3.056 |


### B.3 Agreement and stability

| measure | raters | items | value |
|---|---|---|---|
| fleiss_kappa | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 768 | 0.527 |
| cohen_kappa | deepseek/deepseek-v4-pro/qwen/qwen4-max | 768 | 0.535 |
| cohen_kappa | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 768 | 0.572 |
| cohen_kappa | qwen/qwen4-max/x-ai/grok-4.7 | 768 | 0.478 |
| fleiss_kappa_has_scene_label | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 278 | 0.623 |

| model | mean_pairwise_jaccard | n_pairs |
|---|---|---|
| deepseek/deepseek-v4-pro | 0.799 | 834 |
| qwen/qwen4-max | 0.926 | 834 |
| x-ai/grok-4.7 | 0.937 | 834 |


### B.4 Panel cost and usage per model

| model | calls | prompt_tokens | completion_tokens | reasoning_tokens | cost_usd | empty_labels |
|---|---|---|---|---|---|---|
| deepseek/deepseek-v4-pro | 834 | 1281745 | 700229 | 663241 | 2.520 | 227 |
| qwen/qwen4-max | 834 | 1282200 | 301968 | 258830 | 2.039 | 200 |
| x-ai/grok-4.7 | 834 | 2271741 | 1631109 | 1595005 | 11.765 | 249 |


### B.5 Labels proposed per model (majority-of-runs sets) and run-level label counts

| model | run | responses | mean_labels | mean_scene_labels | no_label_share |
|---|---|---|---|---|---|
| deepseek/deepseek-v4-pro | 1 | 278 | 1.629 | 0.468 | 0.263 |
| deepseek/deepseek-v4-pro | 2 | 278 | 1.651 | 0.421 | 0.266 |
| deepseek/deepseek-v4-pro | 3 | 278 | 1.594 | 0.381 | 0.288 |
| qwen/qwen4-max | 1 | 278 | 1.871 | 0.741 | 0.241 |
| qwen/qwen4-max | 2 | 278 | 1.871 | 0.730 | 0.241 |
| qwen/qwen4-max | 3 | 278 | 1.896 | 0.759 | 0.237 |
| x-ai/grok-4.7 | 1 | 278 | 1.752 | 0.554 | 0.302 |
| x-ai/grok-4.7 | 2 | 278 | 1.784 | 0.540 | 0.302 |
| x-ai/grok-4.7 | 3 | 278 | 1.795 | 0.558 | 0.291 |


### B.6 Gold-B label frequency by case (gold-A)

| case | label | artists | qid | scene_level |
|---|---|---|---|---|
| Amapiano | amapiano | 67 | Q85741139 | 7 |
| Amapiano | house | 9 | Q20502 | 0 |
| Amapiano | kwaito | 7 | Q956717 | 0 |
| Amapiano | hip hop | 6 | Q11401 | 0 |
| Amapiano | gqom | 4 | Q29973057 | 1 |
| Amapiano | private school piano | 3 |  | 3 |
| Amapiano | afropop | 2 | Q972634 | 0 |
| Amapiano | afro tech | 1 | Q123413364 | 0 |
| Amapiano | afro-house | 1 | Q388100 | 0 |
| Amapiano | afrobeats | 1 | Q25099840 | 0 |
| Amapiano | bacardi | 1 | Q135369460 | 0 |
| Amapiano | bacardi house | 1 | Q135369460 | 1 |
| Amapiano | broken beat | 1 | Q2406633 | 0 |
| Amapiano | deep house | 1 | Q874038 | 0 |
| Amapiano | deep tech | 1 | Q112829330 | 0 |
| Amapiano | edm | 1 | Q851213 | 0 |
| Amapiano | hip-hop | 1 | Q11401 | 0 |
| Amapiano | isbhujwa | 1 |  | 1 |
| Amapiano | lounge music | 1 | Q1141081 | 0 |
| Amapiano | maskandi | 1 | Q6783396 | 0 |
| Amapiano | new age bacardi | 1 |  | 1 |
| Amapiano | nu jazz | 1 | Q1136331 | 0 |
| Amapiano | pantsula | 1 |  | 0 |
| Amapiano | popiano | 1 |  | 1 |
| Amapiano | soulful house | 1 | Q60729751 | 0 |
| Amapiano | techno | 1 | Q170611 | 0 |
| Asian Underground | asian underground | 21 | Q1976128 | 21 |
| Asian Underground | drum and bass | 8 | Q188994 | 0 |
| Asian Underground | bhangra | 4 | Q854844 | 0 |
| Asian Underground | dub | 3 | Q212688 | 0 |
| Asian Underground | electronic | 3 | Q9778 | 0 |
| Asian Underground | dance music | 2 | Q316930 | 0 |
| Asian Underground | electronic music | 2 | Q9778 | 0 |
| Asian Underground | electronica | 2 | Q817138 | 0 |
| Asian Underground | hip hop | 2 | Q11401 | 0 |
| Asian Underground | hip-hop | 2 | Q11401 | 0 |
| Asian Underground | indian classical music | 2 | Q1323698 | 0 |
| Asian Underground | jungle | 2 | Q1102161 | 0 |
| Asian Underground | world music | 2 | Q205049 | 0 |
| Asian Underground | ambient | 1 | Q193207 | 0 |
| Asian Underground | asian-r&b fusion | 1 |  | 0 |
| Asian Underground | bhangra-r&b fusion | 1 |  | 1 |
| Asian Underground | bollywood | 1 |  | 0 |
| Asian Underground | breakbeat | 1 | Q663519 | 0 |
| Asian Underground | british bhangra | 1 |  | 1 |
| Asian Underground | contemporary r&b | 1 | Q850412 | 0 |
| Asian Underground | dubstep | 1 | Q20474 | 0 |
| Asian Underground | edm | 1 | Q851213 | 0 |
| Asian Underground | electronic dance music | 1 | Q851213 | 0 |
| Asian Underground | electronic folk | 1 | Q107486984 | 1 |
| Asian Underground | ethno-techno | 1 | Q2549052 | 0 |
| Asian Underground | film score | 1 | Q492264 | 0 |
| Asian Underground | filmi | 1 | Q6942022 | 0 |
| Asian Underground | flamenco | 1 | Q9764 | 0 |
| Asian Underground | funk | 1 | Q164444 | 0 |
| Asian Underground | house | 1 | Q20502 | 0 |
| Asian Underground | indian electronic | 1 |  | 0 |
| Asian Underground | jazz | 1 | Q8341 | 0 |
| Asian Underground | qawwali | 1 | Q512410 | 0 |
| Asian Underground | ragga jungle | 1 | Q2710523 | 1 |
| Asian Underground | reggae | 1 | Q9794 | 0 |
| Asian Underground | synth-funk | 1 | Q30632022 | 0 |
| Asian Underground | techno | 1 | Q170611 | 0 |
| Asian Underground | trip hop | 1 | Q205560 | 0 |
| Asian Underground | uk asian music | 1 |  | 1 |
| Asian Underground | uk garage | 1 | Q1165777 | 0 |
| Asian Underground | world fusion | 1 | Q4020968 | 0 |
| Kyiv | techno | 8 | Q170611 | 0 |
| Kyiv | ambient | 3 | Q193207 | 0 |
| Kyiv | electro | 3 | Q217597 | 0 |
| Kyiv | electronic | 3 | Q9778 | 0 |
| Kyiv | experimental | 3 | Q1640319 | 0 |
| Kyiv | industrial | 3 | Q487965 | 0 |
| Kyiv | acid | 2 | Q341364 | 0 |
| Kyiv | ebm | 2 | Q372103 | 0 |
| Kyiv | electronica | 2 | Q817138 | 0 |
| Kyiv | trance | 2 | Q170435 | 0 |
| Kyiv | cxema | 1 |  | 1 |
| Kyiv | dark electro | 1 | Q4155078 | 1 |
| Kyiv | drone | 1 | Q650316 | 0 |
| Kyiv | electroacoustic | 1 | Q1326777 | 0 |
| Kyiv | industrial techno | 1 | Q29480448 | 0 |
| Kyiv | jungle | 1 | Q1102161 | 0 |
| Kyiv | kyiv queer scene | 1 |  | 1 |
| Kyiv | leftfield techno | 1 |  | 0 |
| Kyiv | noise | 1 | Q726239 | 0 |
| Kyiv | post-dubstep | 1 | Q106130091 | 1 |
| Kyiv | power electronics | 1 | Q2687544 | 1 |
| Kyiv | tech house | 1 | Q598593 | 0 |
| Kyiv | trip-hop | 1 | Q205560 | 0 |
| Kyiv | ukrainian electronic scene | 1 |  | 1 |
| Mahraganat | mahraganat | 16 | Q25230739 | 9 |
| Mahraganat | shaabi | 5 | Q16323732 | 0 |
| Mahraganat | trap | 2 | Q2913982 | 0 |
| Mahraganat | arabic hip hop | 1 | Q624221 | 0 |
| Mahraganat | egyptian hip hop | 1 | Q5348475 | 1 |
| Mahraganat | egyptian trap | 1 |  | 1 |
| Mahraganat | electro chaabi | 1 | Q25230739 | 1 |
| Mahraganat | garage | 1 | Q211573 | 0 |
| Mahraganat | hip hop | 1 | Q11401 | 0 |
| Mahraganat | hip-hop | 1 | Q11401 | 0 |
| Mahraganat | khaleeji | 1 | Q585588 | 0 |
| Mahraganat | rap | 1 | Q11401 | 0 |
| Mahraganat | rave bass | 1 |  | 1 |
| Neoperreo | neoperreo | 31 | Q96395212 | 31 |
| Neoperreo | reggaeton | 21 | Q202930 | 0 |
| Neoperreo | trap | 8 | Q2913982 | 0 |
| Neoperreo | dembow | 5 | Q16491869 | 0 |
| Neoperreo | dancehall | 3 | Q474027 | 0 |
| Neoperreo | deconstructed club | 3 | Q96376113 | 3 |
| Neoperreo | pop | 3 | Q37073 | 0 |
| Neoperreo | spanish trap | 3 | Q54329757 | 3 |
| Neoperreo | baile funk | 2 | Q1931130 | 0 |
| Neoperreo | cumbia | 2 | Q723418 | 0 |
| Neoperreo | electronic | 2 | Q9778 | 0 |
| Neoperreo | hip hop | 2 | Q11401 | 0 |
| Neoperreo | latin trap | 2 | Q54329757 | 0 |
| Neoperreo | neo-perreo | 2 | Q96395212 | 2 |
| Neoperreo | techno | 2 | Q170611 | 0 |
| Neoperreo | afro house | 1 | Q388100 | 0 |
| Neoperreo | alternative reggaeton | 1 | Q4736555 | 1 |
| Neoperreo | chilango reggaeton | 1 |  | 1 |
| Neoperreo | club music | 1 | Q851213 | 0 |
| Neoperreo | cumbia villera | 1 | Q1143752 | 1 |
| Neoperreo | digital cumbia | 1 | Q1143744 | 1 |
| Neoperreo | europop | 1 | Q517415 | 0 |
| Neoperreo | experimental | 1 | Q1640319 | 0 |
| Neoperreo | hip-hop | 1 | Q11401 | 0 |
| Neoperreo | house | 1 | Q20502 | 0 |
| Neoperreo | industrial | 1 | Q487965 | 0 |
| Neoperreo | kuduro | 1 | Q1191544 | 0 |
| Neoperreo | noise | 1 | Q726239 | 0 |
| Neoperreo | perreo | 1 |  | 0 |
| Neoperreo | perreo-pop | 1 |  | 1 |
| Neoperreo | progressive r&b | 1 | Q105334717 | 0 |
| Neoperreo | rap | 1 | Q11401 | 0 |
| Neoperreo | synthpop | 1 | Q1298934 | 0 |
| Neoperreo | trance | 1 | Q170435 | 0 |


### B.7 Complete gold-B (all artists, all labels)

| artist_id | name | case | label | ontology_id | level | n_models | annotator | n_urls |
|---|---|---|---|---|---|---|---|---|
| AMA-001 | 2Point1 | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-002 | 2wobunnies | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-003 | Aymos | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| AMA-004 | Babalwa M | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-004 | Babalwa M | Amapiano | popiano |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-004 | Babalwa M | Amapiano | private school piano |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-005 | Bassie | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-006 | Busta 929 | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-007 | Ceeka RSA | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-008 | Ch'cco | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-009 | Costa Titch | Amapiano | Hip hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-009 | Costa Titch | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-010 | Cyfred | Amapiano | Bacardi | Q135369460 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-010 | Cyfred | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-011 | Daliwonga | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-012 | DBN Gogo | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-012 | DBN Gogo | Amapiano | Kwaito | Q956717 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-013 | De Mthuda | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-014 | DJ Jaivane | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-014 | DJ Jaivane | Amapiano | Private school piano |  | scene | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-015 | DJ Maphorisa | Amapiano | house | Q20502 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-015 | DJ Maphorisa | Amapiano | gqom | Q29973057 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-015 | DJ Maphorisa | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-015 | DJ Maphorisa | Amapiano | kwaito | Q956717 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 3 |
| AMA-015 | DJ Maphorisa | Amapiano | afropop | Q972634 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-016 | DJ Stokie | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-017 | DJ Tshegu | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-018 | Dlala Thukzin | Amapiano | afro tech | Q123413364 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-018 | Dlala Thukzin | Amapiano | gqom | Q29973057 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-018 | Dlala Thukzin | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-019 | Felo Le Tee | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-020 | Focalistic | Amapiano | hip hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-020 | Focalistic | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| AMA-021 | Gaba Cannal | Amapiano | Hip hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-021 | Gaba Cannal | Amapiano | House | Q20502 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-021 | Gaba Cannal | Amapiano | Soulful house | Q60729751 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-021 | Gaba Cannal | Amapiano | Amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-022 | HarryCane | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-023 | Juls | Amapiano | Afrobeats | Q25099840 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-023 | Juls | Amapiano | Amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-024 | Kabza De Small | Amapiano | House | Q20502 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-024 | Kabza De Small | Amapiano | EDM | Q851213 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-024 | Kabza De Small | Amapiano | amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 7 |
| AMA-025 | Kamo Mphela | Amapiano | Gqom | Q29973057 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-025 | Kamo Mphela | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-025 | Kamo Mphela | Amapiano | Kwaito | Q956717 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-025 | Kamo Mphela | Amapiano | Pantsula |  | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-026 | Kelvin Momo | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 6 |
| AMA-026 | Kelvin Momo | Amapiano | private school piano |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-027 | Khalil Harrison | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-028 | King Monada | Amapiano | amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-029 | KMAT | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-030 | Kwiish SA | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-031 | Lady Amar | Amapiano | House | Q20502 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-031 | Lady Amar | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-032 | Major League DJz | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-033 | Mas Musiq | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| AMA-034 | MaWhoo | Amapiano | Maskandi | Q6783396 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-034 | MaWhoo | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-035 | Megadrumz | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-036 | Mellow | Amapiano | Bacardi house | Q135369460 | scene | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-036 | Mellow | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-036 | Mellow | Amapiano | New Age Bacardi |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-037 | MFR Souls | Amapiano | House | Q20502 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-037 | MFR Souls | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 5 |
| AMA-038 | Mr JazziQ | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-039 | Mr Pilato | Amapiano | Hip hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-039 | Mr Pilato | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-040 | Murumba Pitch | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-041 | Myztro | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-042 | Ntate Stunna | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | deep tech | Q112829330 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | nu jazz | Q1136331 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | lounge music | Q1141081 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | house | Q20502 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-043 | Oscar Mbo | Amapiano | broken beat | Q2406633 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | deep house | Q874038 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-044 | Oskido | Amapiano | House | Q20502 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-044 | Oskido | Amapiano | Afro-house | Q388100 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-044 | Oskido | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-044 | Oskido | Amapiano | Kwaito | Q956717 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-045 | Pabi Cooper | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-046 | Pcee | Amapiano | Hip hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-046 | Pcee | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-046 | Pcee | Amapiano | Kwaito | Q956717 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-047 | Royal Musiq | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-048 | Sam Deep | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-049 | Samthing Soweto | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-050 | Scorpion Kings | Amapiano | house | Q20502 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-050 | Scorpion Kings | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-051 | Scotts Maphuma | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-051 | Scotts Maphuma | Amapiano | Kwaito | Q956717 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-052 | Semi Tee | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-053 | Sfarzo Rtee | Amapiano | amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-054 | Sha Sha | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-055 | Shakes | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-056 | Shaunmusiq | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-057 | Sho Madjozi | Amapiano | Hip hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-057 | Sho Madjozi | Amapiano | Gqom | Q29973057 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-057 | Sho Madjozi | Amapiano | Amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-057 | Sho Madjozi | Amapiano | Kwaito | Q956717 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-058 | Soweto's Finest | Amapiano | Amapiano | Q85741139 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-058 | Soweto's Finest | Amapiano | Isbhujwa |  | scene | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| AMA-059 | Stixx | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-060 | TeepeeMassoxs | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-061 | TitoM | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-062 | TNK MusiQ | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-063 | Tyler ICU | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| AMA-064 | uLazi | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-065 | Uncle Waffles | Amapiano | amapiano | Q85741139 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 5 |
| AMA-065 | Uncle Waffles | Amapiano | Afropop | Q972634 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-066 | Vigro Deep | Amapiano | Techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-066 | Vigro Deep | Amapiano | House | Q20502 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-066 | Vigro Deep | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| AMA-067 | Young Stunna | Amapiano | hip-hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-067 | Young Stunna | Amapiano | Amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| AMA-068 | Zee Nxumalo | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| ASI-002 | A. R. Rahman | Asian Underground | World music | Q205049 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-002 | A. R. Rahman | Asian Underground | Film score | Q492264 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-002 | A. R. Rahman | Asian Underground | Filmi | Q6942022 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-002 | A. R. Rahman | Asian Underground | Electronic music | Q9778 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-003 | Amar | Asian Underground | UK garage | Q1165777 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-003 | Amar | Asian Underground | Asian underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-003 | Amar | Asian Underground | Electronic | Q9778 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-004 | Ananda Shankar | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-005 | Apache Indian | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-006 | Asian Dub Foundation | Asian Underground | drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| ASI-006 | Asian Dub Foundation | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-006 | Asian Dub Foundation | Asian Underground | dub | Q212688 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| ASI-006 | Asian Dub Foundation | Asian Underground | Ragga jungle | Q2710523 | scene | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-007 | Badmarsh | Asian Underground | Hip hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-007 | Badmarsh | Asian Underground | Indian classical music | Q1323698 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-007 | Badmarsh | Asian Underground | drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-007 | Badmarsh | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-007 | Badmarsh | Asian Underground | electronic dance music | Q851213 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-008 | Bandish Projekt | Asian Underground | electronic folk | Q107486984 | scene | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-008 | Bandish Projekt | Asian Underground | Drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-008 | Bandish Projekt | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-008 | Bandish Projekt | Asian Underground | Dubstep | Q20474 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-008 | Bandish Projekt | Asian Underground | EDM | Q851213 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-008 | Bandish Projekt | Asian Underground | Indian electronic |  | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-009 | Black Star Liner | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-009 | Black Star Liner | Asian Underground | dub | Q212688 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-009 | Black Star Liner | Asian Underground | dance music | Q316930 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-010 | DJ Vix | Asian Underground | UK Asian music |  | scene | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| ASI-011 | Dum Dum Project | Asian Underground | synth-funk | Q30632022 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-011 | Dum Dum Project | Asian Underground | Bollywood |  | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-013 | Fun-Da-Mental | Asian Underground | hip-hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-013 | Fun-Da-Mental | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-013 | Fun-Da-Mental | Asian Underground | ethno-techno | Q2549052 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-013 | Fun-Da-Mental | Asian Underground | World fusion | Q4020968 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-013 | Fun-Da-Mental | Asian Underground | Qawwali | Q512410 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| ASI-013 | Fun-Da-Mental | Asian Underground | Electronica | Q817138 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-015 | Jay Sean | Asian Underground | Hip hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-015 | Jay Sean | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-015 | Jay Sean | Asian Underground | Contemporary R&B | Q850412 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-015 | Jay Sean | Asian Underground | Bhangra | Q854844 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-015 | Jay Sean | Asian Underground | Bhangra-R&B fusion |  | scene | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 2 |
| ASI-016 | Joi | Asian Underground | techno | Q170611 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-016 | Joi | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-016 | Joi | Asian Underground | Dub | Q212688 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-016 | Joi | Asian Underground | dance music | Q316930 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-017 | Juttla | Asian Underground | funk | Q164444 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-017 | Juttla | Asian Underground | drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-017 | Juttla | Asian Underground | house | Q20502 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-017 | Juttla | Asian Underground | reggae | Q9794 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-018 | Kingsuk Biswas | Asian Underground | drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-018 | Kingsuk Biswas | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-018 | Kingsuk Biswas | Asian Underground | breakbeat | Q663519 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-018 | Kingsuk Biswas | Asian Underground | electronic | Q9778 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-019 | M.I.A. | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-020 | Mo Magic | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-021 | Nitin Sawhney | Asian Underground | hip-hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-021 | Nitin Sawhney | Asian Underground | Drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-021 | Nitin Sawhney | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-021 | Nitin Sawhney | Asian Underground | Electronica | Q817138 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| ASI-021 | Nitin Sawhney | Asian Underground | Jazz | Q8341 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-021 | Nitin Sawhney | Asian Underground | Flamenco | Q9764 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-023 | Panjabi MC | Asian Underground | jungle | Q1102161 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-023 | Panjabi MC | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-023 | Panjabi MC | Asian Underground | bhangra | Q854844 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-025 | Rishi Rich | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-025 | Rishi Rich | Asian Underground | Bhangra | Q854844 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-025 | Rishi Rich | Asian Underground | Asian-R&B fusion |  | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| ASI-026 | State of Bengal | Asian Underground | jungle | Q1102161 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-026 | State of Bengal | Asian Underground | drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-026 | State of Bengal | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| ASI-026 | State of Bengal | Asian Underground | Electronic | Q9778 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-027 | Swami | Asian Underground | world music | Q205049 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-027 | Swami | Asian Underground | bhangra | Q854844 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-027 | Swami | Asian Underground | electronic music | Q9778 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-027 | Swami | Asian Underground | British bhangra |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-028 | Talvin Singh | Asian Underground | Indian classical music | Q1323698 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| ASI-028 | Talvin Singh | Asian Underground | Drum and bass | Q188994 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| ASI-028 | Talvin Singh | Asian Underground | Ambient | Q193207 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-028 | Talvin Singh | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| ASI-028 | Talvin Singh | Asian Underground | Trip hop | Q205560 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-029 | TJ Rehmi | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| ASI-030 | Uzma | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-007 | Demian Feriy | Kyiv | Experimental | Q1640319 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-007 | Demian Feriy | Kyiv | Electronica | Q817138 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-009 | DJ Tool | Kyiv | Trance | Q170435 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-009 | DJ Tool | Kyiv | Techno | Q170611 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-009 | DJ Tool | Kyiv | Electro | Q217597 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-009 | DJ Tool | Kyiv | Acid | Q341364 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-009 | DJ Tool | Kyiv | EBM | Q372103 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-009 | DJ Tool | Kyiv | Tech House | Q598593 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-011 | Gael | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-011 | Gael | Kyiv | Industrial techno | Q29480448 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| KYI-011 | Gael | Kyiv | Industrial | Q487965 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-011 | Gael | Kyiv | Kyiv queer scene |  | scene | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-012 | Hanna Svirska | Kyiv | ambient | Q193207 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-013 | Incorrect Waves | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-014 | John Object | Kyiv | Electronic | Q9778 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-017 | Koloah | Kyiv | post-dubstep | Q106130091 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-017 | Koloah | Kyiv | jungle | Q1102161 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-017 | Koloah | Kyiv | trip-hop | Q205560 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-017 | Koloah | Kyiv | electro |  | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| KYI-017 | Koloah | Kyiv | Ukrainian electronic scene |  | scene | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-018 | Lectromagnetique | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-018 | Lectromagnetique | Kyiv | acid | Q341364 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| KYI-018 | Lectromagnetique | Kyiv | dark electro | Q4155078 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-018 | Lectromagnetique | Kyiv | electronic | Q9778 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-018 | Lectromagnetique | Kyiv | electro |  | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| KYI-022 | Nastya Vogan | Kyiv | Techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-022 | Nastya Vogan | Kyiv | Industrial | Q487965 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-023 | Oleksii Podat | Kyiv | ambient | Q193207 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-023 | Oleksii Podat | Kyiv | power electronics | Q2687544 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-023 | Oleksii Podat | Kyiv | drone | Q650316 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-023 | Oleksii Podat | Kyiv | noise | Q726239 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-024 | Omon Breaker | Kyiv | Techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-024 | Omon Breaker | Kyiv | EBM | Q372103 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-024 | Omon Breaker | Kyiv | Industrial | Q487965 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-028 | Recid | Kyiv | Techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-031 | Tofudj | Kyiv | Experimental | Q1640319 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-031 | Tofudj | Kyiv | Ambient | Q193207 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-031 | Tofudj | Kyiv | Electronica | Q817138 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-032 | Ujif Notfound | Kyiv | Electroacoustic | Q1326777 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-032 | Ujif Notfound | Kyiv | Experimental | Q1640319 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-032 | Ujif Notfound | Kyiv | Electronic | Q9778 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-032 | Ujif Notfound | Kyiv | Leftfield Techno |  | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-033 | Voin Oruwu | Kyiv | Trance | Q170435 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-033 | Voin Oruwu | Kyiv | Techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| KYI-033 | Voin Oruwu | Kyiv | Cxema |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| MAH-001 | 3enba | Mahraganat | hip-hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-001 | 3enba | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-002 | Abyusif | Mahraganat | Hip hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-002 | Abyusif | Mahraganat | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-002 | Abyusif | Mahraganat | Egyptian hip hop | Q5348475 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-003 | Amr Haha | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-004 | DJ Figo | Mahraganat | Shaabi | Q16323732 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-004 | DJ Figo | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| MAH-006 | El Dakhlaweya | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| MAH-007 | El Madfaagya | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| MAH-008 | El Sawareekh | Mahraganat | Shaabi | Q16323732 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-008 | El Sawareekh | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-009 | Filo | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-010 | Hamo Bika | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-011 | Hassan Shakosh | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-012 | Mohamed Ramadan | Mahraganat | Rap | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-012 | Mohamed Ramadan | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-012 | Mohamed Ramadan | Mahraganat | Khaleeji | Q585588 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| MAH-013 | Oka | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-014 | Oka W Ortega | Mahraganat | Mahraganat | Q25230739 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| MAH-015 | Omar Kamal | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-016 | Ortega | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-017 | Rozzma | Mahraganat | shaabi | Q16323732 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-017 | Rozzma | Mahraganat | garage | Q211573 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-017 | Rozzma | Mahraganat | Electro chaabi | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| MAH-017 | Rozzma | Mahraganat | rave bass |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-018 | Sadat | Mahraganat | shaabi | Q16323732 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-018 | Sadat | Mahraganat | mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| MAH-019 | Wegz | Mahraganat | Shaabi | Q16323732 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-019 | Wegz | Mahraganat | Mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-019 | Wegz | Mahraganat | Trap | Q2913982 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-019 | Wegz | Mahraganat | Arabic hip hop | Q624221 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| MAH-019 | Wegz | Mahraganat | Egyptian trap |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-001 | Arca | Neoperreo | Experimental | Q1640319 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 2 |
| NEO-001 | Arca | Neoperreo | industrial | Q487965 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 2 |
| NEO-001 | Arca | Neoperreo | Noise | Q726239 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-001 | Arca | Neoperreo | deconstructed club | Q96376113 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| NEO-001 | Arca | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| NEO-001 | Arca | Neoperreo | Electronic | Q9778 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| NEO-002 | Bad Gyal | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-003 | Bellakath | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-003 | Bellakath | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-004 | Charly Gynn | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-004 | Charly Gynn | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-004 | Charly Gynn | Neoperreo | Chilango reggaeton |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-004 | Charly Gynn | Neoperreo | perreo |  | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-005 | cherry chola | Neoperreo | Reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-005 | cherry chola | Neoperreo | Neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-006 | Chico Sonido | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| NEO-007 | Dinamarca | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| NEO-007 | Dinamarca | Neoperreo | Dancehall | Q474027 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-007 | Dinamarca | Neoperreo | Deconstructed club | Q96376113 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-007 | Dinamarca | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| NEO-008 | DJ Sustancia | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-009 | El Plvybxy | Neoperreo | Neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-010 | Florentino | Neoperreo | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-010 | Florentino | Neoperreo | baile funk | Q1931130 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-010 | Florentino | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-010 | Florentino | Neoperreo | dancehall | Q474027 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-010 | Florentino | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| NEO-011 | Isabella Lovestory | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-011 | Isabella Lovestory | Neoperreo | pop | Q37073 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-011 | Isabella Lovestory | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| NEO-011 | Isabella Lovestory | Neoperreo | perreo-pop |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-012 | Jace Kimura | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-012 | Jace Kimura | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-013 | Jamez Manuel | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 3 |
| NEO-014 | Kelman Duran | Neoperreo | deconstructed club | Q96376113 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-014 | Kelman Duran | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-015 | Khaled | Neoperreo | rap | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-015 | Khaled | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-015 | Khaled | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-016 | King Doudou | Neoperreo | digital cumbia | Q1143744 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-016 | King Doudou | Neoperreo | cumbia villera | Q1143752 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-016 | King Doudou | Neoperreo | dembow | Q16491869 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-016 | King Doudou | Neoperreo | baile funk | Q1931130 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-016 | King Doudou | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-016 | King Doudou | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-017 | La Favi | Neoperreo | progressive R&B | Q105334717 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| NEO-017 | La Favi | Neoperreo | dembow | Q16491869 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-017 | La Favi | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-017 | La Favi | Neoperreo | Latin trap | Q54329757 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-017 | La Favi | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| NEO-018 | La Goony Chonga | Neoperreo | hip hop | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-018 | La Goony Chonga | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-018 | La Goony Chonga | Neoperreo | Latin trap | Q54329757 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-018 | La Goony Chonga | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-019 | La Zowi | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-019 | La Zowi | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-019 | La Zowi | Neoperreo | Spanish trap | Q54329757 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-019 | La Zowi | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-020 | lila sky | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-021 | Lizz | Neoperreo | Neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-022 | MC Buzz | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-022 | MC Buzz | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-022 | MC Buzz | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-023 | Ms Nina | Neoperreo | dembow | Q16491869 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-023 | Ms Nina | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 5 |
| NEO-023 | Ms Nina | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-023 | Ms Nina | Neoperreo | cumbia | Q723418 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-023 | Ms Nina | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 6 |
| NEO-024 | Paul Marmota | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-024 | Paul Marmota | Neoperreo | club music | Q851213 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| NEO-024 | Paul Marmota | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 4 |
| NEO-025 | Rosa Perreo | Neoperreo | hip-hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-025 | Rosa Perreo | Neoperreo | dembow | Q16491869 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-025 | Rosa Perreo | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-025 | Rosa Perreo | Neoperreo | house | Q20502 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-025 | Rosa Perreo | Neoperreo | trap | Q2913982 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-025 | Rosa Perreo | Neoperreo | neo-perreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-026 | Rosa Pistola | Neoperreo | Neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-027 | Sasha Sathya | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-027 | Sasha Sathya | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-027 | Sasha Sathya | Neoperreo | dancehall | Q474027 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-027 | Sasha Sathya | Neoperreo | cumbia | Q723418 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-027 | Sasha Sathya | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-028 | Sassyggirl | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-028 | Sassyggirl | Neoperreo | electronic | Q9778 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-029 | Six Sex | Neoperreo | trance | Q170435 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-029 | Six Sex | Neoperreo | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-029 | Six Sex | Neoperreo | alternative reggaeton | Q4736555 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-029 | Six Sex | Neoperreo | europop | Q517415 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-029 | Six Sex | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-030 | Somadamantina | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-030 | Somadamantina | Neoperreo | Spanish trap | Q54329757 | scene | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| NEO-031 | Taichu | Neoperreo | pop | Q37073 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| NEO-031 | Taichu | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-032 | Talisto | Neoperreo | synthpop | Q1298934 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-032 | Talisto | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 2 |
| NEO-032 | Talisto | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-033 | TECH GRL | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-034 | Tomasa del Real | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 5 |
| NEO-034 | Tomasa del Real | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 6 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | kuduro | Q1191544 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | dembow | Q16491869 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | pop | Q37073 | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | Afro house | Q388100 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | Neo-perreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-036 | Yung Beef | Neoperreo | Hip hop | Q11401 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-036 | Yung Beef | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-036 | Yung Beef | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-036 | Yung Beef | Neoperreo | Spanish trap | Q54329757 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| AMA-X02 | DJ Stoks | Amapiano | amapiano | Q85741139 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X02 | Cornershop | Asian Underground | Alternative rock | Q11366 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| ASI-X02 | Cornershop | Asian Underground | Indie rock | Q183504 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X02 | Cornershop | Asian Underground | Britpop | Q189045 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X02 | Cornershop | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X02 | Cornershop | Asian Underground | Noise pop | Q2545135 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X03 | James Asher | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X09 | Orchestral World Groove | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X11 | ShivaNova | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X12 | Sister India | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X15 | Viragi | Asian Underground | Asian Underground | Q1976128 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| ASI-X15 | Viragi | Asian Underground | Dance | Q851213 | genre | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X01 | Alex Schultz | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X02 | Bakunn | Kyiv | Breakbeat Hardcore | Q1585075 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X02 | Bakunn | Kyiv | Techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X02 | Bakunn | Kyiv | Electro | Q217597 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X02 | Bakunn | Kyiv | Breaks | Q65937774 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X03 | Danilenko | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X04 | E03 | Kyiv | Experimental | Q1640319 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X04 | E03 | Kyiv | Ambient | Q193207 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X04 | E03 | Kyiv | Electronica | Q817138 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X06 | Gulaev | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X08 | Ostap Oleksyn | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X09 | Pogulyay | Kyiv | Experimental | Q1640319 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X09 | Pogulyay | Kyiv | Ambient | Q193207 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X09 | Pogulyay | Kyiv | Electronica | Q817138 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X12 | Vitalii Shevchenko | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| KYI-X13 | Алексей Быстрый | Kyiv | techno | Q170611 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-X04 | Benzima | Mahraganat | Mahraganat | Q25230739 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| MAH-X09 | Hoda Nasser | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-X10 | Khaled Maykal | Mahraganat | Mahraganat | Q25230739 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| MAH-X12 | Mafia El Avatar02 | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-X15 | Ngom | Mahraganat | mahraganat | Q25230739 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-X17 | Ramy Blazin | Mahraganat | Mahraganat | Q25230739 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| MAH-X18 | Team Matbaa | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| MAH-X19 | The Synaptik | Mahraganat | Trap | Q2913982 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| MAH-X20 | حسن البرنس | Mahraganat | Mahraganat | Q25230739 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X05 | Coral Casino | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X05 | Coral Casino | Neoperreo | neo-perreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X08 | El Jordan 23 | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X09 | Esa Mi Pau | Neoperreo | Reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X09 | Esa Mi Pau | Neoperreo | Chilango reggaeton |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X13 | Jossie A | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X16 | Kinder Malo | Neoperreo | trap | Q2913982 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X16 | Kinder Malo | Neoperreo | Barcelona trap |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X19 | Las Sucias | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X19 | Las Sucias | Neoperreo | Industrial | Q487965 | genre | 2 | deepseek/deepseek-v4-pro/qwen/qwen4-max | 1 |
| NEO-X19 | Las Sucias | Neoperreo | noise | Q726239 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X19 | Las Sucias | Neoperreo | Neo-perreo | Q96395212 | scene | 2 | qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X19 | Las Sucias | Neoperreo | perreo |  | genre | 2 | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 1 |
| NEO-X21 | Maldy | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X22 | NATTI NATASHA | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X23 | Pieri | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X26 | Santa Muerte | Neoperreo | dembow | Q16491869 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X26 | Santa Muerte | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X26 | Santa Muerte | Neoperreo | neo-perreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X27 | Sara Hebe | Neoperreo | Rap | Q11401 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X28 | Standly | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X33 | York Delhampa | Neoperreo | reggaeton | Q202930 | genre | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X33 | York Delhampa | Neoperreo | Chilango reggaeton |  | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |
| NEO-X34 | Young Miko | Neoperreo | neoperreo | Q96395212 | scene | 3 | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 1 |


### B.8 Uncertain artists (no gold-B label)

| artist_id | name | case | gold_a | has_evidence_page |
|---|---|---|---|---|
| ASI-014 | Future Soundz of India | Asian Underground | True | False |
| ASI-012 | Equal I | Asian Underground | True | False |
| ASI-022 | Osmani Soundz | Asian Underground | True | False |
| ASI-001 | 4 Hero | Asian Underground | True | True |
| KYI-002 | Biøs | Kyiv | True | True |
| KYI-003 | Bodro | Kyiv | True | True |
| KYI-006 | D.Dan | Kyiv | True | True |
| KYI-008 | Distortion (UA) | Kyiv | True | True |
| KYI-010 | Ezy | Kyiv | True | True |
| KYI-015 | Julia Govor | Kyiv | True | True |
| KYI-019 | Lostlojic | Kyiv | True | True |
| KYI-001 | Andriy Kostyukov | Kyiv | True | True |
| KYI-005 | Chaosy | Kyiv | True | True |
| KYI-016 | Katarina Gryvul | Kyiv | True | True |
| KYI-021 | Maryana Klochko | Kyiv | True | True |
| KYI-020 | Louwave | Kyiv | True | True |
| KYI-027 | Radiant Futur | Kyiv | True | True |
| KYI-034 | Wulffius | Kyiv | True | True |
| KYI-030 | Stanislav Tolkachev | Kyiv | True | True |
| KYI-026 | Potreba | Kyiv | True | True |
| KYI-025 | Poly Chain | Kyiv | True | True |
| KYI-004 | Borys | Kyiv | True | True |
| KYI-029 | Spekulant | Kyiv | True | True |
| MAH-005 | DJ Totti | Mahraganat | True | True |
| AMA-X01 | Blacko SA | Amapiano | False | False |
| AMA-X03 | Enny Man Da Guitar | Amapiano | False | False |
| AMA-X04 | Khathapillar | Amapiano | False | False |
| AMA-X05 | Mariechan | Amapiano | False | False |
| AMA-X06 | SLY. | Amapiano | False | True |
| AMA-X07 | The Therapist | Amapiano | False | False |
| AMA-X08 | Vetkuk | Amapiano | False | False |
| ASI-X01 | Bhangra Knights | Asian Underground | False | False |
| ASI-X04 | Kwanzaa Posse | Asian Underground | False | False |
| ASI-X05 | Lelonek | Asian Underground | False | False |
| ASI-X06 | Maad Ethics | Asian Underground | False | True |
| ASI-X07 | Marco Polo Cecere | Asian Underground | False | False |
| ASI-X08 | Mykel Angel | Asian Underground | False | False |
| ASI-X10 | Shazia Manzoor | Asian Underground | False | False |
| ASI-X13 | The Milky Bar Kid | Asian Underground | False | False |
| ASI-X14 | Trellis | Asian Underground | False | False |
| ASI-X16 | Zeb | Asian Underground | False | False |
| KYI-X05 | Genetica | Kyiv | False | True |
| KYI-X07 | Hatroneli (Mitya Ostudinov) | Kyiv | False | True |
| KYI-X10 | Raavel | Kyiv | False | False |
| KYI-X11 | Sider | Kyiv | False | False |
| MAH-X01 | Abosahar | Mahraganat | False | True |
| MAH-X02 | ABW ALshW8 - FRSKA - ASTRIW - KABW TWZI3 ABW ALshW8 | Mahraganat | False | True |
| MAH-X03 | Awad El Doukhy | Mahraganat | False | True |
| MAH-X05 | Bonbony | Mahraganat | False | False |
| MAH-X06 | El Mokh | Mahraganat | False | False |
| MAH-X07 | Fiftyano Beats | Mahraganat | False | False |
| MAH-X08 | Hantbaks | Mahraganat | False | False |
| MAH-X11 | Liqid | Mahraganat | False | True |
| MAH-X13 | Monika X Umi | Mahraganat | False | False |
| MAH-X14 | Muqata'a | Mahraganat | False | True |
| MAH-X16 | Org Osama El Soger | Mahraganat | False | True |
| NEO-X01 | Babydoll | Neoperreo | False | False |
| NEO-X02 | Bruno LC | Neoperreo | False | False |
| NEO-X03 | Caleb Calloway | Neoperreo | False | False |
| NEO-X04 | Cloroformo | Neoperreo | False | False |
| NEO-X06 | Damelove | Neoperreo | False | False |
| NEO-X07 | Deprerreo | Neoperreo | False | False |
| NEO-X10 | Eurowitch | Neoperreo | False | False |
| NEO-X11 | Future Angel | Neoperreo | False | False |
| NEO-X12 | Jhon Tara | Neoperreo | False | False |
| NEO-X14 | K.HOLE KARDASHIAN PACK | Neoperreo | False | False |
| NEO-X15 | Kelvin T | Neoperreo | False | False |
| NEO-X17 | La Albany | Neoperreo | False | False |
| NEO-X18 | La Cebolla | Neoperreo | False | False |
| NEO-X20 | Machetero | Neoperreo | False | False |
| NEO-X24 | RASTRI | Neoperreo | False | False |
| NEO-X25 | Rattlesnakke | Neoperreo | False | False |
| NEO-X29 | Stripclab | Neoperreo | False | False |
| NEO-X30 | Sylvia | Neoperreo | False | False |
| NEO-X31 | Sückie | Neoperreo | False | False |
| NEO-X32 | Tengo Flow | Neoperreo | False | False |


### B.9 Rejected labels (disagreement log), frequency

| case | label | reason | artists |
|---|---|---|---|
| Amapiano | house | single model | 5 |
| Amapiano | kwaito | single model | 4 |
| Amapiano | electro | single model | 2 |
| Amapiano | gqom | single model | 2 |
| Amapiano | african pop | single model | 1 |
| Amapiano | afro house | single model | 1 |
| Amapiano | afro-fused house | single model | 1 |
| Amapiano | afrotech | single model | 1 |
| Amapiano | commercial house | single model | 1 |
| Amapiano | deep house | single model | 1 |
| Amapiano | electronic | single model | 1 |
| Amapiano | experimental amapiano | single model | 1 |
| Amapiano | jazz | single model | 1 |
| Amapiano | neo-soul | single model | 1 |
| Amapiano | pretoria amapiano | single model | 1 |
| Amapiano | r&b | single model | 1 |
| Amapiano | r&b/soul | single model | 1 |
| Amapiano | rave | single model | 1 |
| Amapiano | reggae | single model | 1 |
| Amapiano | soul | single model | 1 |
| Amapiano | south african electronic music | single model | 1 |
| Amapiano | south african hip hop | single model | 1 |
| Amapiano | trapiano | single model | 1 |
| Asian Underground | dance music | single model | 5 |
| Asian Underground | electronic | single model | 5 |
| Asian Underground | dance | single model | 4 |
| Asian Underground | bollywood | single model | 3 |
| Asian Underground | asian underground | single model | 2 |
| Asian Underground | breakbeat | single model | 2 |
| Asian Underground | british asian music | single model | 2 |
| Asian Underground | dancehall | single model | 2 |
| Asian Underground | electro | single model | 2 |
| Asian Underground | electronica | single model | 2 |
| Asian Underground | future asian beat | single model | 2 |
| Asian Underground | indian music | single model | 2 |
| Asian Underground | jazz | single model | 2 |
| Asian Underground | r&b | single model | 2 |
| Asian Underground | alternative dub | single model | 1 |
| Asian Underground | asian dance | single model | 1 |
| Asian Underground | asian music | single model | 1 |
| Asian Underground | bengali ethnic music | single model | 1 |
| Asian Underground | bhangra | single model | 1 |
| Asian Underground | bhangra-r&b | single model | 1 |
| Asian Underground | bhangra-r&b fusion | single model | 1 |
| Asian Underground | bollywood music | single model | 1 |
| Asian Underground | british asian music scene | single model | 1 |
| Asian Underground | contemporary r&b | single model | 1 |
| Asian Underground | deep house | single model | 1 |
| Asian Underground | drum and bass | single model | 1 |
| Asian Underground | eastern classical music | single model | 1 |
| Asian Underground | electronic dance music | single model | 1 |
| Asian Underground | electronic pop | single model | 1 |
| Asian Underground | folktronica | single model | 1 |
| Asian Underground | hip hop | single model | 1 |
| Asian Underground | hip-hop | single model | 1 |
| Asian Underground | indian classical music | single model | 1 |
| Asian Underground | indian film music | single model | 1 |
| Asian Underground | indian pop | single model | 1 |
| Asian Underground | jungle | single model | 1 |
| Asian Underground | oriental classical music | single model | 1 |
| Asian Underground | political hip hop | single model | 1 |
| Asian Underground | psychedelic rock | single model | 1 |
| Asian Underground | punjabi music | single model | 1 |
| Asian Underground | punk rock | single model | 1 |
| Asian Underground | r&b-bhangra fusion | single model | 1 |
| Asian Underground | raga rock | single model | 1 |
| Asian Underground | ragga | single model | 1 |
| Asian Underground | rap rock | single model | 1 |
| Asian Underground | rock | single model | 1 |
| Asian Underground | tablatronics | single model | 1 |
| Asian Underground | tech house | single model | 1 |
| Asian Underground | uk club scene | single model | 1 |
| Asian Underground | uk garage | single model | 1 |
| Asian Underground | urban | single model | 1 |
| Asian Underground | urban music | single model | 1 |
| Asian Underground | worldbeat | single model | 1 |
| Kyiv | electro | single model | 7 |
| Kyiv | kyiv rave scene | single model | 7 |
| Kyiv | ukraine's independent music scene | single model | 7 |
| Kyiv | ukrainian independent music scene | single model | 7 |
| Kyiv | kyiv techno | single model | 6 |
| Kyiv | cxema | single model | 5 |
| Kyiv | electronic | single model | 5 |
| Kyiv | experimental | single model | 5 |
| Kyiv | trance | single model | 5 |
| Kyiv | ukrainian electronic scene | single model | 5 |
| Kyiv | techno | single model | 4 |
| Kyiv | ukrainian techno | single model | 4 |
| Kyiv | acid | single model | 3 |
| Kyiv | ebm | single model | 3 |
| Kyiv | tech house | single model | 3 |
| Kyiv | breaks | single model | 2 |
| Kyiv | cxema (kyiv rave scene) | single model | 2 |
| Kyiv | kyiv rave culture | single model | 2 |
| Kyiv | kyiv scene | single model | 2 |
| Kyiv | ukrainian electronic music | single model | 2 |
| Kyiv | ukrainian rave scene | single model | 2 |
| Kyiv | ambient drone | single model | 1 |
| Kyiv | ambient techno | single model | 1 |
| Kyiv | bass music | single model | 1 |
| Kyiv | breakbeat | single model | 1 |
| Kyiv | experimental electronic | single model | 1 |
| Kyiv | hardcore | single model | 1 |
| Kyiv | industrial techno | single model | 1 |
| Kyiv | kyiv | single model | 1 |
| Kyiv | kyiv electronic scene | single model | 1 |
| Kyiv | kyiv rave scene (cxema) | single model | 1 |
| Kyiv | kyiv techno scene | single model | 1 |
| Kyiv | kyiv's queer scene | single model | 1 |
| Kyiv | leftfield techno | single model | 1 |
| Kyiv | mala junta | single model | 1 |
| Kyiv | melodic noise | single model | 1 |
| Kyiv | new-club | single model | 1 |
| Kyiv | rave | single model | 1 |
| Kyiv | trance-infused techno | single model | 1 |
| Kyiv | trap | single model | 1 |
| Kyiv | ukrainian electronic | single model | 1 |
| Kyiv | ukrainian electronic music scene | single model | 1 |
| Kyiv | ukrainian rave | single model | 1 |
| Kyiv | ukrainian rave culture | single model | 1 |
| Mahraganat | mahraganat | single model | 7 |
| Mahraganat | egyptian hip hop | single model | 2 |
| Mahraganat | electronic | single model | 2 |
| Mahraganat | rap | single model | 2 |
| Mahraganat | shaabi | single model | 2 |
| Mahraganat | afrobeats | single model | 1 |
| Mahraganat | arak trap | single model | 1 |
| Mahraganat | bass music | single model | 1 |
| Mahraganat | chaâbi | single model | 1 |
| Mahraganat | drill | single model | 1 |
| Mahraganat | edm | single model | 1 |
| Mahraganat | egyptian rap | single model | 1 |
| Mahraganat | egyptian trap | single model | 1 |
| Mahraganat | electro chaabi | single model | 1 |
| Mahraganat | experimental electro | single model | 1 |
| Mahraganat | experimental electronic | single model | 1 |
| Mahraganat | hip hop | single model | 1 |
| Mahraganat | hip-hop | single model | 1 |
| Mahraganat | mumble rap | single model | 1 |
| Mahraganat | rave | single model | 1 |
| Mahraganat | techno | single model | 1 |
| Mahraganat | trap | single model | 1 |
| Neoperreo | reggaeton | single model | 9 |
| Neoperreo | perreo | single model | 3 |
| Neoperreo | dembow | single model | 2 |
| Neoperreo | latin alternative | single model | 2 |
| Neoperreo | neoperreo | single model | 2 |
| Neoperreo | r&b | single model | 2 |
| Neoperreo | urban | single model | 2 |
| Neoperreo | alternative pop | single model | 1 |
| Neoperreo | alternative reggaeton | single model | 1 |
| Neoperreo | ambient | single model | 1 |
| Neoperreo | atlanta trap | single model | 1 |
| Neoperreo | barcelona trap scene | single model | 1 |
| Neoperreo | buenos aires electronic underground | single model | 1 |
| Neoperreo | buenos aires transfeminist underground | single model | 1 |
| Neoperreo | buenos aires underground | single model | 1 |
| Neoperreo | buenos aires underground electronic scene | single model | 1 |
| Neoperreo | buenos aires underground transfeminist scene | single model | 1 |
| Neoperreo | chilango reggaeton | single model | 1 |
| Neoperreo | chilango reggaeton (mexico city reggaeton scene) | single model | 1 |
| Neoperreo | chilango reggaeton (mexico city reggaeton) | single model | 1 |
| Neoperreo | dance music | single model | 1 |
| Neoperreo | dancehall | single model | 1 |
| Neoperreo | edm | single model | 1 |
| Neoperreo | electronic | single model | 1 |
| Neoperreo | electronic music | single model | 1 |
| Neoperreo | experimental | single model | 1 |
| Neoperreo | experimental club | single model | 1 |
| Neoperreo | experimental electronic | single model | 1 |
| Neoperreo | flamenco | single model | 1 |
| Neoperreo | goth 'n' grind | single model | 1 |
| Neoperreo | hard fusion | single model | 1 |
| Neoperreo | houston club scene | single model | 1 |
| Neoperreo | hyper-reggaeton | single model | 1 |
| Neoperreo | industrial | single model | 1 |
| Neoperreo | industrial hip hop | single model | 1 |
| Neoperreo | latin dance music | single model | 1 |
| Neoperreo | latin trap | single model | 1 |
| Neoperreo | lo-fi | single model | 1 |
| Neoperreo | mexican reggaeton | single model | 1 |
| Neoperreo | música urbana | single model | 1 |
| Neoperreo | noise | single model | 1 |
| Neoperreo | playa pop | single model | 1 |
| Neoperreo | ragga | single model | 1 |
| Neoperreo | raptor house | single model | 1 |
| Neoperreo | rave | single model | 1 |
| Neoperreo | rave music | single model | 1 |
| Neoperreo | reggaetón | single model | 1 |
| Neoperreo | spanish trap | single model | 1 |
| Neoperreo | techno | single model | 1 |
| Neoperreo | trance | single model | 1 |
| Neoperreo | trap | single model | 1 |
| Neoperreo | trip hop | single model | 1 |
| Neoperreo | urban music | single model | 1 |


### B.10 Label → Wikidata QID mapping used by gold-B

| label | norm | qid | wikidata_label |
|---|---|---|---|
| Acid | acid | Q341364 | acid house |
| African pop | african pop | Q972634 | African popular music |
| Afro house | afro house | Q388100 | Afro house |
| Afro tech | afro tech | Q123413364 | Afro tech |
| Afro-fused house | afro fused house |  |  |
| Afro-house | afro house | Q388100 | Afro house |
| Afrobeats | afrobeats | Q25099840 | Afrobeats |
| Afropop | afropop | Q972634 | African popular music |
| Afrotech | afrotech | Q123413364 | Afro tech |
| Alternative | alternative | Q11366 | alternative rock |
| Alternative Dub | alternative dub |  |  |
| Alternative pop | alternative pop | Q95469495 | alternative pop |
| Alternative reggaeton | alternative reggaeton | Q4736555 | alternative reggaeton |
| Alternative rock | alternative rock | Q11366 | alternative rock |
| Amapiano | amapiano | Q85741139 | Amapiano |
| Ambient | ambient | Q193207 | ambient music |
| Arabic hip hop | arabic hip hop | Q624221 | Arabic hip-hop |
| Arak Trap | arak trap |  |  |
| Asian Underground | asian underground | Q1976128 | Asian Underground |
| Asian dance | asian dance |  |  |
| Asian music | asian | Q525073 | music of Asia |
| Asian underground | asian underground | Q1976128 | Asian Underground |
| Asian-R&B fusion | asian r&b fusion |  |  |
| Atlanta trap | atlanta trap |  |  |
| Bacardi | bacardi | Q135369460 | bacardi |
| Bacardi house | bacardi house | Q135369460 | bacardi |
| Baile funk | baile funk | Q1931130 | funk carioca |
| Barcelona trap | barcelona trap |  |  |
| Barcelona trap scene | barcelona trap scene |  |  |
| Bass music | bass | Q2346991 | UK bass |
| Bengali ethnic music | bengali ethnic |  |  |
| Bhangra | bhangra | Q854844 | bhangra |
| Bhangra-R&B | bhangra r&b |  |  |
| Bhangra-R&B fusion | bhangra r&b fusion |  |  |
| Bollywood | bollywood |  |  |
| Bollywood music | bollywood | Q6942022 | Bollywood film music |
| Breakbeat | breakbeat | Q663519 | breakbeat |
| Breakbeat Hardcore | breakbeat hardcore | Q1585075 | breakbeat hardcore |
| Breakbeat hardcore | breakbeat hardcore | Q1585075 | breakbeat hardcore |
| Breaks | breaks | Q65937774 | breaks |
| British Asian music | british asian |  |  |
| British Asian music scene | british asian music scene |  |  |
| British bhangra | british bhangra |  |  |
| Britpop | britpop | Q189045 | Britpop |
| Broken beat | broken beat | Q2406633 | broken beat |
| Buenos Aires electronic underground | buenos aires electronic underground |  |  |
| Buenos Aires transfeminist underground | buenos aires transfeminist underground |  |  |
| Buenos Aires underground | buenos aires underground |  |  |
| Buenos Aires underground electronic scene | buenos aires underground electronic scene |  |  |
| Buenos Aires underground transfeminist scene | buenos aires underground transfeminist scene |  |  |
| CXEMA | cxema |  |  |
| Chilango reggaeton | chilango reggaeton |  |  |
| Chilango reggaeton (Mexico City reggaeton scene) | chilango reggaeton mexico city reggaeton scene |  |  |
| Chilango reggaeton (Mexico City reggaeton) | chilango reggaeton mexico city reggaeton |  |  |
| Commercial House | commercial house |  |  |
| Contemporary R&B | contemporary r&b | Q850412 | contemporary R&B |
| Cumbia | cumbia | Q723418 | cumbia |
| Cumbia villera | cumbia villera | Q1143752 | cumbia villera |
| Cxema | cxema |  |  |
| Cxema (Kyiv rave scene) | cxema kyiv rave scene |  |  |
| Dance | dance | Q851213 | electronic dance music |
| Dance Music | dance | Q316930 | dance music |
| Dancehall | dancehall | Q474027 | dancehall |
| Dark electro | dark electro | Q4155078 | dark electro |
| Deconstructed Club | deconstructed club | Q96376113 | deconstructed club |
| Deconstructed club | deconstructed club | Q96376113 | deconstructed club |
| Deep House | deep house | Q874038 | deep house |
| Deep house | deep house | Q874038 | deep house |
| Deep tech | deep tech | Q112829330 | deep tech |
| Dembow | dembow | Q16491869 | Dominican dembow |
| Digital cumbia | digital cumbia | Q1143744 | digital cumbia |
| Drill | drill | Q15697534 | drill |
| Drone | drone | Q650316 | drone music |
| Drum and Bass | drum and bass | Q188994 | drum and bass |
| Drum and bass | drum and bass | Q188994 | drum and bass |
| Dub | dub | Q212688 | dub music |
| Dubstep | dubstep | Q20474 | dubstep |
| EBM | ebm | Q372103 | electronic body music |
| EDM | edm | Q851213 | electronic dance music |
| Eastern classical music | eastern classical |  |  |
| Egyptian electro | egyptian electro | Q25230739 | mahraganat |
| Egyptian hip hop | egyptian hip hop | Q5348475 | Egyptian hip-hop |
| Egyptian hip-hop | egyptian hip hop | Q5348475 | Egyptian hip-hop |
| Egyptian rap | egyptian rap | Q5348475 | Egyptian hip-hop |
| Egyptian trap | egyptian trap |  |  |
| Electro | electro | Q217597 | electro |
| Electro Chaabi | electro chaabi | Q25230739 | mahraganat |
| Electro Shaabi | electro shaabi | Q25230739 | mahraganat |
| Electro chaabi | electro chaabi | Q25230739 | mahraganat |
| Electro shaabi | electro shaabi | Q25230739 | mahraganat |
| Electro-shaabi | electro shaabi | Q25230739 | mahraganat |
| Electroacoustic | electroacoustic | Q1326777 | electroacoustic music |
| Electronic | electronic | Q9778 | electronic music |
| Electronic dance music | electronic dance | Q851213 | electronic dance music |
| Electronic folk | electronic folk | Q107486984 | electro-folk |
| Electronic music | electronic | Q9778 | electronic music |
| Electronic pop | electronic pop | Q116985035 | electronic pop |
| Electronica | electronica | Q817138 | electronica |
| Ethno-techno | ethno techno | Q2549052 | ethnic electronica |
| Europop | europop | Q517415 | Europop |
| Experimental | experimental | Q1640319 | experimental music |
| Experimental Club | experimental club | Q110527222 | experimental club music |
| Experimental amapiano | experimental amapiano |  |  |
| Experimental electronic | experimental electronic | Q105763581 | experimental electronic music |
| Film score | film score | Q492264 | film score |
| Filmi | filmi | Q6942022 | Bollywood film music |
| Flamenco | flamenco | Q9764 | flamenco |
| Folktronica | folktronica | Q1435509 | folktronica |
| Funk | funk | Q164444 | funk |
| Future Asian Beat | future asian beat |  |  |
| Garage | garage | Q211573 | garage rock |
| Gqom | gqom | Q29973057 | gqom |
| Hard Fusion | hard fusion |  |  |
| Hardcore | hardcore | Q10922 | hardcore punk |
| Hip Hop | hip hop | Q11401 | hip-hop |
| Hip hop | hip hop | Q11401 | hip-hop |
| Hip-hop | hip hop | Q11401 | hip-hop |
| House | house | Q20502 | house music |
| Houston club scene | houston club scene |  |  |
| Indian Electronic | indian electronic |  |  |
| Indian classical | indian classical | Q1323698 | Indian classical music |
| Indian classical music | indian classical | Q1323698 | Indian classical music |
| Indian electronic | indian electronic |  |  |
| Indian film music | indian film | Q544440 | Indian film music |
| Indian music | indian | Q531426 | music of India |
| Indian pop | indian pop | Q3535998 | Indian pop |
| Indie rock | indie rock | Q183504 | indie rock |
| Industrial | industrial | Q487965 | industrial music |
| Industrial Techno | industrial techno | Q29480448 | industrial techno |
| Industrial techno | industrial techno | Q29480448 | industrial techno |
| Isbhujwa | isbhujwa |  |  |
| Jazz | jazz | Q8341 | jazz |
| Jungle | jungle | Q1102161 | jungle |
| Khaleeji | khaleeji | Q585588 | Khaliji |
| Kuduro | kuduro | Q1191544 | kuduro |
| Kwaito | kwaito | Q956717 | kwaito |
| Kyiv | kyiv |  |  |
| Kyiv electronic scene | kyiv electronic scene |  |  |
| Kyiv queer scene | kyiv queer scene |  |  |
| Kyiv rave culture | kyiv rave culture |  |  |
| Kyiv rave scene | kyiv rave scene |  |  |
| Kyiv rave scene (Cxema) | kyiv rave scene cxema |  |  |
| Kyiv scene | kyiv scene |  |  |
| Kyiv techno | kyiv techno |  |  |
| Kyiv techno scene | kyiv techno scene |  |  |
| Kyiv's queer scene | kyivs queer scene |  |  |
| Latin alternative | latin alternative | Q1089050 | Latin alternative |
| Latin dance music | latin dance | Q118744385 | Latin dance music |
| Latin trap | latin trap | Q54329757 | Latin trap |
| Leftfield Techno | leftfield techno |  |  |
| Lounge music | lounge | Q1141081 | lounge music |
| Mahragan | mahragan | Q25230739 | mahraganat |
| Mahraganat | mahraganat | Q25230739 | mahraganat |
| Mala Junta | mala junta |  |  |
| Maskandi | maskandi | Q6783396 | maskandi |
| Mexican reggaeton | mexican reggaeton |  |  |
| Mumble rap | mumble rap | Q30638997 | mumble rap |
| Neo-perreo | neo perreo | Q96395212 | neoperreo |
| Neoperreo | neoperreo | Q96395212 | neoperreo |
| New Age Bacardi | new age bacardi |  |  |
| New age bacardi | new age bacardi |  |  |
| Noise | noise | Q726239 | noise music |
| Noise pop | noise pop | Q2545135 | noise pop |
| Nu jazz | nu jazz | Q1136331 | nu jazz |
| Oriental classical music | oriental classical |  |  |
| Pantsula | pantsula |  |  |
| Political hip hop | political hip hop | Q969663 | political hip-hop |
| Pop | pop | Q37073 | pop music |
| Popiano | popiano |  |  |
| Post-dubstep | post dubstep | Q106130091 | post-dubstep |
| Power electronics | power electronics | Q2687544 | power electronics |
| Pretoria amapiano | pretoria amapiano |  |  |
| Private school piano | private school piano |  |  |
| Progressive R&B | progressive r&b | Q105334717 | progressive soul |
| Psychedelic rock | psychedelic rock | Q206159 | psychedelic rock |
| Punjabi music | punjabi |  |  |
| Qawwali | qawwali | Q512410 | qawwali |
| R&B | r&b | Q45981 | rhythm and blues |
| R&B-bhangra fusion | r&b bhangra fusion |  |  |
| R&B/Soul | r&b soul |  |  |
| R&B/soul | r&b soul |  |  |
| Ragga | ragga | Q740911 | ragga |
| Ragga jungle | ragga jungle | Q2710523 | ragga jungle |
| Rap | rap | Q11401 | hip-hop |
| Rap rock | rap rock | Q877693 | rap rock |
| Raptor house | raptor house | Q5071702 | changa tuki |
| Rave | rave |  |  |
| Rave bass | rave bass |  |  |
| Reggae | reggae | Q9794 | reggae |
| Reggaeton | reggaeton | Q202930 | reggaeton |
| Shaabi | shaabi | Q16323732 | shaabi |
| Soulful House | soulful house | Q60729751 | soulful house |
| Soulful house | soulful house | Q60729751 | soulful house |
| South African electronic music | south african electronic |  |  |
| South African hip hop | south african hip hop | Q130247893 | South African hip hop |
| Spanish trap | spanish trap | Q54329757 | Latin trap |
| Synth-funk | synth funk | Q30632022 | synth funk |
| Synthpop | synthpop | Q1298934 | synth-pop |
| Tablatronics | tablatronics |  |  |
| Tech House | tech house | Q598593 | tech house |
| Tech house | tech house | Q598593 | tech house |
| Techno | techno | Q170611 | techno |
| Trance | trance | Q170435 | trance |
| Trance-infused techno | trance infused techno |  |  |
| Trap | trap | Q2913982 | trap music |
| Trapiano | trapiano |  |  |
| Trip Hop | trip hop | Q205560 | trip hop |
| Trip hop | trip hop | Q205560 | trip hop |
| Trip-hop | trip hop | Q205560 | trip hop |
| UK Asian | uk asian |  |  |
| UK Asian music | uk asian |  |  |
| UK club scene | uk club scene |  |  |
| UK garage | uk garage | Q1165777 | UK garage |
| Ukraine's independent music scene | ukraines independent music scene |  |  |
| Ukrainian electronic | ukrainian electronic |  |  |
| Ukrainian electronic music | ukrainian electronic |  |  |
| Ukrainian electronic music scene | ukrainian electronic music scene |  |  |
| Ukrainian electronic scene | ukrainian electronic scene |  |  |
| Ukrainian independent music scene | ukrainian independent music scene |  |  |
| Ukrainian rave | ukrainian rave |  |  |
| Ukrainian rave culture | ukrainian rave culture |  |  |
| Ukrainian rave scene | ukrainian rave scene |  |  |
| Ukrainian techno | ukrainian techno |  |  |
| Urban music | urban | Q2529400 | urban contemporary |
| World fusion | world fusion | Q4020968 | world fusion |
| World music | world | Q205049 | world music |
| acid | acid | Q341364 | acid house |
| afro tech | afro tech | Q123413364 | Afro tech |
| afro-house | afro house | Q388100 | Afro house |
| afrobeats | afrobeats | Q25099840 | Afrobeats |
| afropop | afropop | Q972634 | African popular music |
| alternative dub | alternative dub |  |  |
| alternative pop | alternative pop | Q95469495 | alternative pop |
| alternative reggaeton | alternative reggaeton | Q4736555 | alternative reggaeton |
| amapiano | amapiano | Q85741139 | Amapiano |
| ambient | ambient | Q193207 | ambient music |
| ambient drone | ambient drone |  |  |
| ambient techno | ambient techno | Q9149801 | ambient techno |
| baile funk | baile funk | Q1931130 | funk carioca |
| bashment | bashment | Q474027 | dancehall |
| bass music | bass | Q2346991 | UK bass |
| bhangra | bhangra | Q854844 | bhangra |
| breakbeat | breakbeat | Q663519 | breakbeat |
| broken beat | broken beat | Q2406633 | broken beat |
| chaâbi | chaâbi | Q2961766 | Algerian chaabi |
| chilango reggaeton | chilango reggaeton |  |  |
| club music | club | Q851213 | electronic dance music |
| contemporary R&B | contemporary r&b | Q850412 | contemporary R&B |
| cumbia | cumbia | Q723418 | cumbia |
| cumbia villera | cumbia villera | Q1143752 | cumbia villera |
| dance | dance | Q851213 | electronic dance music |
| dance music | dance | Q316930 | dance music |
| dancehall | dancehall | Q474027 | dancehall |
| dark electro | dark electro | Q4155078 | dark electro |
| deconstructed club | deconstructed club | Q96376113 | deconstructed club |
| deep house | deep house | Q874038 | deep house |
| deep tech | deep tech | Q112829330 | deep tech |
| dembow | dembow | Q16491869 | Dominican dembow |
| digital cumbia | digital cumbia | Q1143744 | digital cumbia |
| drone | drone | Q650316 | drone music |
| drum and bass | drum and bass | Q188994 | drum and bass |
| dub | dub | Q212688 | dub music |
| dubstep | dubstep | Q20474 | dubstep |
| electro | electro |  |  |
| electro chaabi | electro chaabi |  |  |
| electro shaabi | electro shaabi | Q25230739 | mahraganat |
| electro-chaabi | electro chaabi | Q25230739 | mahraganat |
| electro-chaâbi | electro chaâbi | Q25230739 | mahraganat |
| electro-shaabi | electro shaabi | Q25230739 | mahraganat |
| electroacoustic | electroacoustic | Q1326777 | electroacoustic music |
| electronic | electronic | Q9778 | electronic music |
| electronic dance music | electronic dance | Q851213 | electronic dance music |
| electronic folk | electronic folk | Q107486984 | electro-folk |
| electronic music | electronic | Q9778 | electronic music |
| electronic pop | electronic pop | Q116985035 | electronic pop |
| electronica | electronica | Q817138 | electronica |
| ethno-techno | ethno techno | Q2549052 | ethnic electronica |
| europop | europop | Q517415 | Europop |
| experimental | experimental | Q1640319 | experimental music |
| experimental electro | experimental electro | Q110584468 | experimental electro |
| experimental electronic | experimental electronic | Q105763581 | experimental electronic music |
| experimental music | experimental | Q1640319 | experimental music |
| filmi | filmi | Q6942022 | Bollywood film music |
| flamenco | flamenco | Q9764 | flamenco |
| funk | funk | Q164444 | funk |
| garage | garage | Q211573 | garage rock |
| goth 'n' grind | goth n grind |  |  |
| gqom | gqom | Q29973057 | gqom |
| hard fusion | hard fusion |  |  |
| hip hop | hip hop | Q11401 | hip-hop |
| hip-hop | hip hop | Q11401 | hip-hop |
| house | house | Q20502 | house music |
| house music | house | Q20502 | house music |
| hyper-reggaeton | hyper reggaeton |  |  |
| indie rock | indie rock | Q183504 | indie rock |
| industrial | industrial | Q487965 | industrial music |
| industrial hip hop | industrial hip hop | Q2004156 | industrial hip-hop |
| industrial music | industrial | Q487965 | industrial music |
| industrial techno | industrial techno | Q29480448 | industrial techno |
| jazz | jazz | Q8341 | jazz |
| jungle | jungle | Q1102161 | jungle |
| kuduro | kuduro | Q1191544 | kuduro |
| kwaito | kwaito | Q956717 | kwaito |
| leftfield techno | leftfield techno |  |  |
| lo-fi | lo fi | Q1507298 | lo-fi music |
| lounge | lounge | Q1141081 | lounge music |
| lounge music | lounge | Q1141081 | lounge music |
| mahraganat | mahraganat | Q25230739 | mahraganat |
| melodic noise | melodic noise |  |  |
| mumble rap | mumble rap | Q30638997 | mumble rap |
| música urbana | música urbana | Q2529400 | urban contemporary |
| neo-perreo | neo perreo | Q96395212 | neoperreo |
| neo-soul | neo soul | Q268253 | neo soul |
| neoperreo | neoperreo | Q96395212 | neoperreo |
| new-club | new club |  |  |
| noise | noise | Q726239 | noise music |
| noise pop | noise pop | Q2545135 | noise pop |
| nu jazz | nu jazz | Q1136331 | nu jazz |
| pantsula | pantsula |  |  |
| perreo | perreo |  |  |
| perreo-pop | perreo pop |  |  |
| playa pop | playa pop |  |  |
| pop | pop | Q37073 | pop music |
| popiano | popiano |  |  |
| post-dubstep | post dubstep | Q106130091 | post-dubstep |
| power electronics | power electronics | Q2687544 | power electronics |
| private school piano | private school piano |  |  |
| progressive R&B | progressive r&b | Q105334717 | progressive soul |
| punk rock | punk rock | Q3071 | punk rock |
| qawwali | qawwali | Q512410 | qawwali |
| raga rock | raga rock | Q1702909 | raga rock |
| ragga | ragga | Q740911 | ragga |
| ragga jungle | ragga jungle | Q2710523 | ragga jungle |
| raggajungle | raggajungle | Q2710523 | ragga jungle |
| rap | rap | Q11401 | hip-hop |
| rap rock | rap rock | Q877693 | rap rock |
| raptor house | raptor house | Q5071702 | changa tuki |
| rave | rave |  |  |
| rave bass | rave bass |  |  |
| rave music | rave | Q898709 | rave music |
| reggae | reggae | Q9794 | reggae |
| reggaeton | reggaeton | Q202930 | reggaeton |
| reggaetón | reggaetón | Q202930 | reggaeton |
| rock | rock | Q11399 | rock music |
| shaabi | shaabi | Q16323732 | shaabi |
| soul | soul | Q131272 | soul |
| soulful house | soulful house | Q60729751 | soulful house |
| synth-funk | synth funk | Q30632022 | synth funk |
| synthpop | synthpop | Q1298934 | synth-pop |
| tech house | tech house | Q598593 | tech house |
| techno | techno | Q170611 | techno |
| trance | trance | Q170435 | trance |
| trap | trap | Q2913982 | trap music |
| trip hop | trip hop | Q205560 | trip hop |
| trip-hop | trip hop | Q205560 | trip hop |
| urban | urban |  |  |
| urban music | urban | Q2529400 | urban contemporary |
| world fusion | world fusion | Q4020968 | world fusion |
| world music | world | Q205049 | world music |
| worldbeat | worldbeat | Q2064394 | worldbeat |


## C. E1: metadata density


### C.1 Coverage, population = goldA (k, n, share, 95% Wilson CI)

| case | indicator | k | n | share | ci_low | ci_high |
|---|---|---|---|---|---|---|
| Amapiano | MBID (confirmed) | 32 | 68 | 0.471 | 0.357 | 0.588 |
| Amapiano | >=1 MB genre | 8 | 68 | 0.118 | 0.061 | 0.215 |
| Amapiano | >=1 MB tag | 8 | 68 | 0.118 | 0.061 | 0.215 |
| Amapiano | Wikidata | 8 | 68 | 0.118 | 0.061 | 0.215 |
| Amapiano | >=1 Wikipedia article | 8 | 68 | 0.118 | 0.061 | 0.215 |
| Amapiano | Deezer page | 63 | 68 | 0.926 | 0.839 | 0.968 |
| Amapiano | LB similar artists | 4 | 68 | 0.059 | 0.023 | 0.142 |
| Amapiano | iTunes artist | 65 | 68 | 0.956 | 0.878 | 0.985 |
| Amapiano | MB candidate only (unresolved) | 30 | 68 | 0.441 | 0.329 | 0.559 |
| Asian Underground | MBID (confirmed) | 29 | 30 | 0.967 | 0.833 | 0.994 |
| Asian Underground | >=1 MB genre | 12 | 30 | 0.400 | 0.246 | 0.577 |
| Asian Underground | >=1 MB tag | 15 | 30 | 0.500 | 0.332 | 0.668 |
| Asian Underground | Wikidata | 17 | 30 | 0.567 | 0.392 | 0.726 |
| Asian Underground | >=1 Wikipedia article | 16 | 30 | 0.533 | 0.361 | 0.698 |
| Asian Underground | Deezer page | 20 | 30 | 0.667 | 0.488 | 0.808 |
| Asian Underground | LB similar artists | 25 | 30 | 0.833 | 0.664 | 0.927 |
| Asian Underground | iTunes artist | 20 | 30 | 0.667 | 0.488 | 0.808 |
| Asian Underground | MB candidate only (unresolved) | 1 | 30 | 0.033 | 0.006 | 0.167 |
| Kyiv | MBID (confirmed) | 25 | 34 | 0.735 | 0.569 | 0.854 |
| Kyiv | >=1 MB genre | 4 | 34 | 0.118 | 0.047 | 0.266 |
| Kyiv | >=1 MB tag | 4 | 34 | 0.118 | 0.047 | 0.266 |
| Kyiv | Wikidata | 0 | 34 | 0 | 0 | 0.102 |
| Kyiv | >=1 Wikipedia article | 0 | 34 | 0 | 0 | 0.102 |
| Kyiv | Deezer page | 13 | 34 | 0.382 | 0.239 | 0.550 |
| Kyiv | LB similar artists | 3 | 34 | 0.088 | 0.030 | 0.230 |
| Kyiv | iTunes artist | 30 | 34 | 0.882 | 0.734 | 0.953 |
| Kyiv | MB candidate only (unresolved) | 9 | 34 | 0.265 | 0.146 | 0.431 |
| Mahraganat | MBID (confirmed) | 4 | 19 | 0.211 | 0.085 | 0.433 |
| Mahraganat | >=1 MB genre | 0 | 19 | 0 | 0 | 0.168 |
| Mahraganat | >=1 MB tag | 0 | 19 | 0 | 0 | 0.168 |
| Mahraganat | Wikidata | 1 | 19 | 0.053 | 0.009 | 0.246 |
| Mahraganat | >=1 Wikipedia article | 1 | 19 | 0.053 | 0.009 | 0.246 |
| Mahraganat | Deezer page | 8 | 19 | 0.421 | 0.231 | 0.637 |
| Mahraganat | LB similar artists | 1 | 19 | 0.053 | 0.009 | 0.246 |
| Mahraganat | iTunes artist | 12 | 19 | 0.632 | 0.410 | 0.809 |
| Mahraganat | MB candidate only (unresolved) | 9 | 19 | 0.474 | 0.273 | 0.683 |
| Neoperreo | MBID (confirmed) | 23 | 36 | 0.639 | 0.476 | 0.775 |
| Neoperreo | >=1 MB genre | 9 | 36 | 0.250 | 0.138 | 0.411 |
| Neoperreo | >=1 MB tag | 9 | 36 | 0.250 | 0.138 | 0.411 |
| Neoperreo | Wikidata | 8 | 36 | 0.222 | 0.117 | 0.381 |
| Neoperreo | >=1 Wikipedia article | 8 | 36 | 0.222 | 0.117 | 0.381 |
| Neoperreo | Deezer page | 28 | 36 | 0.778 | 0.619 | 0.883 |
| Neoperreo | LB similar artists | 16 | 36 | 0.444 | 0.295 | 0.604 |
| Neoperreo | iTunes artist | 26 | 36 | 0.722 | 0.560 | 0.842 |
| Neoperreo | MB candidate only (unresolved) | 12 | 36 | 0.333 | 0.202 | 0.497 |


### C.1 Coverage, population = confirmed (k, n, share, 95% Wilson CI)

| case | indicator | k | n | share | ci_low | ci_high |
|---|---|---|---|---|---|---|
| Amapiano | MBID (confirmed) | 32 | 32 | 1 | 0.893 | 1 |
| Amapiano | >=1 MB genre | 8 | 32 | 0.250 | 0.133 | 0.421 |
| Amapiano | >=1 MB tag | 8 | 32 | 0.250 | 0.133 | 0.421 |
| Amapiano | Wikidata | 8 | 32 | 0.250 | 0.133 | 0.421 |
| Amapiano | >=1 Wikipedia article | 8 | 32 | 0.250 | 0.133 | 0.421 |
| Amapiano | Deezer page | 32 | 32 | 1 | 0.893 | 1 |
| Amapiano | LB similar artists | 4 | 32 | 0.125 | 0.050 | 0.281 |
| Amapiano | iTunes artist | 32 | 32 | 1 | 0.893 | 1 |
| Amapiano | MB candidate only (unresolved) | 0 | 32 | 0 | 0 | 0.107 |
| Asian Underground | MBID (confirmed) | 29 | 29 | 1 | 0.883 | 1 |
| Asian Underground | >=1 MB genre | 12 | 29 | 0.414 | 0.255 | 0.593 |
| Asian Underground | >=1 MB tag | 15 | 29 | 0.517 | 0.344 | 0.686 |
| Asian Underground | Wikidata | 17 | 29 | 0.586 | 0.407 | 0.745 |
| Asian Underground | >=1 Wikipedia article | 16 | 29 | 0.552 | 0.375 | 0.716 |
| Asian Underground | Deezer page | 19 | 29 | 0.655 | 0.473 | 0.801 |
| Asian Underground | LB similar artists | 25 | 29 | 0.862 | 0.694 | 0.945 |
| Asian Underground | iTunes artist | 20 | 29 | 0.690 | 0.508 | 0.827 |
| Asian Underground | MB candidate only (unresolved) | 0 | 29 | 0 | 0 | 0.117 |
| Kyiv | MBID (confirmed) | 25 | 25 | 1 | 0.867 | 1 |
| Kyiv | >=1 MB genre | 4 | 25 | 0.160 | 0.064 | 0.347 |
| Kyiv | >=1 MB tag | 4 | 25 | 0.160 | 0.064 | 0.347 |
| Kyiv | Wikidata | 0 | 25 | 0 | 0 | 0.133 |
| Kyiv | >=1 Wikipedia article | 0 | 25 | 0 | 0 | 0.133 |
| Kyiv | Deezer page | 12 | 25 | 0.480 | 0.300 | 0.665 |
| Kyiv | LB similar artists | 3 | 25 | 0.120 | 0.042 | 0.300 |
| Kyiv | iTunes artist | 23 | 25 | 0.920 | 0.750 | 0.978 |
| Kyiv | MB candidate only (unresolved) | 0 | 25 | 0 | 0 | 0.133 |
| Mahraganat | MBID (confirmed) | 4 | 4 | 1 | 0.510 | 1 |
| Mahraganat | >=1 MB genre | 0 | 4 | 0 | 0 | 0.490 |
| Mahraganat | >=1 MB tag | 0 | 4 | 0 | 0 | 0.490 |
| Mahraganat | Wikidata | 1 | 4 | 0.250 | 0.046 | 0.699 |
| Mahraganat | >=1 Wikipedia article | 1 | 4 | 0.250 | 0.046 | 0.699 |
| Mahraganat | Deezer page | 4 | 4 | 1 | 0.510 | 1 |
| Mahraganat | LB similar artists | 1 | 4 | 0.250 | 0.046 | 0.699 |
| Mahraganat | iTunes artist | 4 | 4 | 1 | 0.510 | 1 |
| Mahraganat | MB candidate only (unresolved) | 0 | 4 | 0 | 0 | 0.490 |
| Neoperreo | MBID (confirmed) | 23 | 23 | 1 | 0.857 | 1.000 |
| Neoperreo | >=1 MB genre | 9 | 23 | 0.391 | 0.222 | 0.592 |
| Neoperreo | >=1 MB tag | 9 | 23 | 0.391 | 0.222 | 0.592 |
| Neoperreo | Wikidata | 8 | 23 | 0.348 | 0.188 | 0.551 |
| Neoperreo | >=1 Wikipedia article | 8 | 23 | 0.348 | 0.188 | 0.551 |
| Neoperreo | Deezer page | 23 | 23 | 1 | 0.857 | 1.000 |
| Neoperreo | LB similar artists | 16 | 23 | 0.696 | 0.491 | 0.844 |
| Neoperreo | iTunes artist | 22 | 23 | 0.957 | 0.790 | 0.992 |
| Neoperreo | MB candidate only (unresolved) | 0 | 23 | 0 | -0.000 | 0.143 |


### C.1 Coverage, population = excluded (k, n, share, 95% Wilson CI)

| case | indicator | k | n | share | ci_low | ci_high |
|---|---|---|---|---|---|---|
| Amapiano | MBID (confirmed) | 1 | 8 | 0.125 | 0.022 | 0.471 |
| Amapiano | >=1 MB genre | 0 | 8 | 0 | 0 | 0.324 |
| Amapiano | >=1 MB tag | 0 | 8 | 0 | 0 | 0.324 |
| Amapiano | Wikidata | 0 | 8 | 0 | 0 | 0.324 |
| Amapiano | >=1 Wikipedia article | 0 | 8 | 0 | 0 | 0.324 |
| Amapiano | Deezer page | 7 | 8 | 0.875 | 0.529 | 0.978 |
| Amapiano | LB similar artists | 0 | 8 | 0 | 0 | 0.324 |
| Amapiano | iTunes artist | 0 | 8 | 0 | 0 | 0.324 |
| Amapiano | MB candidate only (unresolved) | 4 | 8 | 0.500 | 0.215 | 0.785 |
| Asian Underground | MBID (confirmed) | 14 | 16 | 0.875 | 0.640 | 0.965 |
| Asian Underground | >=1 MB genre | 3 | 16 | 0.188 | 0.066 | 0.430 |
| Asian Underground | >=1 MB tag | 4 | 16 | 0.250 | 0.102 | 0.495 |
| Asian Underground | Wikidata | 3 | 16 | 0.188 | 0.066 | 0.430 |
| Asian Underground | >=1 Wikipedia article | 2 | 16 | 0.125 | 0.035 | 0.360 |
| Asian Underground | Deezer page | 7 | 16 | 0.438 | 0.231 | 0.668 |
| Asian Underground | LB similar artists | 8 | 16 | 0.500 | 0.280 | 0.720 |
| Asian Underground | iTunes artist | 0 | 16 | 0 | 0 | 0.194 |
| Asian Underground | MB candidate only (unresolved) | 1 | 16 | 0.062 | 0.011 | 0.283 |
| Kyiv | MBID (confirmed) | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | >=1 MB genre | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | >=1 MB tag | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | Wikidata | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | >=1 Wikipedia article | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | Deezer page | 1 | 13 | 0.077 | 0.014 | 0.333 |
| Kyiv | LB similar artists | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | iTunes artist | 0 | 13 | 0 | 0 | 0.228 |
| Kyiv | MB candidate only (unresolved) | 8 | 13 | 0.615 | 0.355 | 0.823 |
| Mahraganat | MBID (confirmed) | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | >=1 MB genre | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | >=1 MB tag | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | Wikidata | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | >=1 Wikipedia article | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | Deezer page | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | LB similar artists | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | iTunes artist | 0 | 20 | 0 | -0.000 | 0.161 |
| Mahraganat | MB candidate only (unresolved) | 5 | 20 | 0.250 | 0.112 | 0.469 |
| Neoperreo | MBID (confirmed) | 8 | 34 | 0.235 | 0.124 | 0.400 |
| Neoperreo | >=1 MB genre | 4 | 34 | 0.118 | 0.047 | 0.266 |
| Neoperreo | >=1 MB tag | 4 | 34 | 0.118 | 0.047 | 0.266 |
| Neoperreo | Wikidata | 5 | 34 | 0.147 | 0.064 | 0.301 |
| Neoperreo | >=1 Wikipedia article | 4 | 34 | 0.118 | 0.047 | 0.266 |
| Neoperreo | Deezer page | 13 | 34 | 0.382 | 0.239 | 0.550 |
| Neoperreo | LB similar artists | 4 | 34 | 0.118 | 0.047 | 0.266 |
| Neoperreo | iTunes artist | 0 | 34 | 0 | 0 | 0.102 |
| Neoperreo | MB candidate only (unresolved) | 16 | 34 | 0.471 | 0.315 | 0.633 |


### C.2 Depth given presence, population = goldA

| case | indicator | n_with_record | n_population | median | q1 | q3 | n_zero |
|---|---|---|---|---|---|---|---|
| Amapiano | n_mb_tags | 32 | 68 | 0 | 0 | 0.250 | 24 |
| Amapiano | n_mb_genres | 32 | 68 | 0 | 0 | 0.250 | 24 |
| Amapiano | n_mb_relations | 32 | 68 | 5 | 2 | 7.250 | 2 |
| Amapiano | n_wd_statements | 8 | 68 | 21 | 16.250 | 32.500 | 0 |
| Amapiano | n_wiki_langs | 8 | 68 | 3.500 | 2 | 6.250 | 0 |
| Amapiano | lb_n_similar | 32 | 68 | 0 | 0 | 0 | 28 |
| Amapiano | deezer_fans | 63 | 68 | 8319 | 1781.500 | 35047 | 0 |
| Amapiano | lb_listeners | 31 | 68 | 147 | 99 | 256 | 0 |
| Asian Underground | n_mb_tags | 29 | 30 | 1 | 0 | 5 | 14 |
| Asian Underground | n_mb_genres | 29 | 30 | 0 | 0 | 3 | 17 |
| Asian Underground | n_mb_relations | 29 | 30 | 9 | 3 | 20 | 0 |
| Asian Underground | n_wd_statements | 17 | 30 | 49 | 19 | 72 | 0 |
| Asian Underground | n_wiki_langs | 17 | 30 | 9 | 2 | 15 | 1 |
| Asian Underground | lb_n_similar | 29 | 30 | 46 | 11 | 100 | 4 |
| Asian Underground | deezer_fans | 20 | 30 | 4454 | 393 | 14874.500 | 0 |
| Asian Underground | lb_listeners | 29 | 30 | 3804 | 999 | 16657 | 0 |
| Kyiv | n_mb_tags | 25 | 34 | 0 | 0 | 0 | 21 |
| Kyiv | n_mb_genres | 25 | 34 | 0 | 0 | 0 | 21 |
| Kyiv | n_mb_relations | 25 | 34 | 5 | 4 | 7 | 0 |
| Kyiv | n_wd_statements | 0 | 34 |  |  |  | 0 |
| Kyiv | n_wiki_langs | 0 | 34 |  |  |  | 0 |
| Kyiv | lb_n_similar | 25 | 34 | 0 | 0 | 0 | 22 |
| Kyiv | deezer_fans | 13 | 34 | 53 | 29 | 184 | 1 |
| Kyiv | lb_listeners | 24 | 34 | 9.500 | 4 | 61.500 | 0 |
| Mahraganat | n_mb_tags | 4 | 19 | 0 | 0 | 0 | 4 |
| Mahraganat | n_mb_genres | 4 | 19 | 0 | 0 | 0 | 4 |
| Mahraganat | n_mb_relations | 4 | 19 | 6 | 4.750 | 8.750 | 0 |
| Mahraganat | n_wd_statements | 1 | 19 | 49 | 49 | 49 | 0 |
| Mahraganat | n_wiki_langs | 1 | 19 | 16 | 16 | 16 | 0 |
| Mahraganat | lb_n_similar | 4 | 19 | 0 | 0 | 0.250 | 3 |
| Mahraganat | deezer_fans | 8 | 19 | 163977.500 | 72905.500 | 364564 | 0 |
| Mahraganat | lb_listeners | 4 | 19 | 185 | 108.750 | 291 | 0 |
| Neoperreo | n_mb_tags | 23 | 36 | 0 | 0 | 3.500 | 14 |
| Neoperreo | n_mb_genres | 23 | 36 | 0 | 0 | 3.500 | 14 |
| Neoperreo | n_mb_relations | 23 | 36 | 10 | 5 | 15 | 0 |
| Neoperreo | n_wd_statements | 8 | 36 | 29 | 23.250 | 57.250 | 0 |
| Neoperreo | n_wiki_langs | 8 | 36 | 4 | 2 | 7.750 | 0 |
| Neoperreo | lb_n_similar | 23 | 36 | 4 | 0 | 32 | 7 |
| Neoperreo | deezer_fans | 28 | 36 | 748.500 | 215.250 | 3066.250 | 0 |
| Neoperreo | lb_listeners | 23 | 36 | 401 | 119 | 918.500 | 0 |


### C.2 Depth given presence, population = confirmed

| case | indicator | n_with_record | n_population | median | q1 | q3 | n_zero |
|---|---|---|---|---|---|---|---|
| Amapiano | n_mb_tags | 32 | 32 | 0 | 0 | 0.250 | 24 |
| Amapiano | n_mb_genres | 32 | 32 | 0 | 0 | 0.250 | 24 |
| Amapiano | n_mb_relations | 32 | 32 | 5 | 2 | 7.250 | 2 |
| Amapiano | n_wd_statements | 8 | 32 | 21 | 16.250 | 32.500 | 0 |
| Amapiano | n_wiki_langs | 8 | 32 | 3.500 | 2 | 6.250 | 0 |
| Amapiano | lb_n_similar | 32 | 32 | 0 | 0 | 0 | 28 |
| Amapiano | deezer_fans | 32 | 32 | 19439 | 3274.500 | 41238.750 | 0 |
| Amapiano | lb_listeners | 31 | 32 | 147 | 99 | 256 | 0 |
| Asian Underground | n_mb_tags | 29 | 29 | 1 | 0 | 5 | 14 |
| Asian Underground | n_mb_genres | 29 | 29 | 0 | 0 | 3 | 17 |
| Asian Underground | n_mb_relations | 29 | 29 | 9 | 3 | 20 | 0 |
| Asian Underground | n_wd_statements | 17 | 29 | 49 | 19 | 72 | 0 |
| Asian Underground | n_wiki_langs | 17 | 29 | 9 | 2 | 15 | 1 |
| Asian Underground | lb_n_similar | 29 | 29 | 46 | 11 | 100 | 4 |
| Asian Underground | deezer_fans | 19 | 29 | 5503 | 522 | 16245 | 0 |
| Asian Underground | lb_listeners | 29 | 29 | 3804 | 999 | 16657 | 0 |
| Kyiv | n_mb_tags | 25 | 25 | 0 | 0 | 0 | 21 |
| Kyiv | n_mb_genres | 25 | 25 | 0 | 0 | 0 | 21 |
| Kyiv | n_mb_relations | 25 | 25 | 5 | 4 | 7 | 0 |
| Kyiv | n_wd_statements | 0 | 25 |  |  |  | 0 |
| Kyiv | n_wiki_langs | 0 | 25 |  |  |  | 0 |
| Kyiv | lb_n_similar | 25 | 25 | 0 | 0 | 0 | 22 |
| Kyiv | deezer_fans | 12 | 25 | 62.500 | 30.750 | 265.750 | 1 |
| Kyiv | lb_listeners | 24 | 25 | 9.500 | 4 | 61.500 | 0 |
| Mahraganat | n_mb_tags | 4 | 4 | 0 | 0 | 0 | 4 |
| Mahraganat | n_mb_genres | 4 | 4 | 0 | 0 | 0 | 4 |
| Mahraganat | n_mb_relations | 4 | 4 | 6 | 4.750 | 8.750 | 0 |
| Mahraganat | n_wd_statements | 1 | 4 | 49 | 49 | 49 | 0 |
| Mahraganat | n_wiki_langs | 1 | 4 | 16 | 16 | 16 | 0 |
| Mahraganat | lb_n_similar | 4 | 4 | 0 | 0 | 0.250 | 3 |
| Mahraganat | deezer_fans | 4 | 4 | 235905.500 | 115893 | 367888.750 | 0 |
| Mahraganat | lb_listeners | 4 | 4 | 185 | 108.750 | 291 | 0 |
| Neoperreo | n_mb_tags | 23 | 23 | 0 | 0 | 3.500 | 14 |
| Neoperreo | n_mb_genres | 23 | 23 | 0 | 0 | 3.500 | 14 |
| Neoperreo | n_mb_relations | 23 | 23 | 10 | 5 | 15 | 0 |
| Neoperreo | n_wd_statements | 8 | 23 | 29 | 23.250 | 57.250 | 0 |
| Neoperreo | n_wiki_langs | 8 | 23 | 4 | 2 | 7.750 | 0 |
| Neoperreo | lb_n_similar | 23 | 23 | 4 | 0 | 32 | 7 |
| Neoperreo | deezer_fans | 23 | 23 | 838 | 371.500 | 3461.500 | 0 |
| Neoperreo | lb_listeners | 23 | 23 | 401 | 119 | 918.500 | 0 |


### C.2 Depth given presence, population = excluded

| case | indicator | n_with_record | n_population | median | q1 | q3 | n_zero |
|---|---|---|---|---|---|---|---|
| Amapiano | n_mb_tags | 1 | 8 | 0 | 0 | 0 | 1 |
| Amapiano | n_mb_genres | 1 | 8 | 0 | 0 | 0 | 1 |
| Amapiano | n_mb_relations | 1 | 8 | 0 | 0 | 0 | 1 |
| Amapiano | n_wd_statements | 0 | 8 |  |  |  | 0 |
| Amapiano | n_wiki_langs | 0 | 8 |  |  |  | 0 |
| Amapiano | lb_n_similar | 1 | 8 | 0 | 0 | 0 | 1 |
| Amapiano | deezer_fans | 7 | 8 | 158 | 91.500 | 216 | 0 |
| Amapiano | lb_listeners | 1 | 8 | 3 | 3 | 3 | 0 |
| Asian Underground | n_mb_tags | 14 | 16 | 0 | 0 | 0.750 | 10 |
| Asian Underground | n_mb_genres | 14 | 16 | 0 | 0 | 0 | 11 |
| Asian Underground | n_mb_relations | 14 | 16 | 2.500 | 1 | 7.250 | 1 |
| Asian Underground | n_wd_statements | 3 | 16 | 31 | 28 | 39.500 | 0 |
| Asian Underground | n_wiki_langs | 3 | 16 | 9 | 4.500 | 11 | 1 |
| Asian Underground | lb_n_similar | 14 | 16 | 9 | 0 | 11 | 6 |
| Asian Underground | deezer_fans | 7 | 16 | 560 | 52 | 917 | 0 |
| Asian Underground | lb_listeners | 14 | 16 | 334 | 239.500 | 948 | 0 |
| Kyiv | n_mb_tags | 0 | 13 |  |  |  | 0 |
| Kyiv | n_mb_genres | 0 | 13 |  |  |  | 0 |
| Kyiv | n_mb_relations | 0 | 13 |  |  |  | 0 |
| Kyiv | n_wd_statements | 0 | 13 |  |  |  | 0 |
| Kyiv | n_wiki_langs | 0 | 13 |  |  |  | 0 |
| Kyiv | lb_n_similar | 0 | 13 |  |  |  | 0 |
| Kyiv | deezer_fans | 1 | 13 | 20 | 20 | 20 | 0 |
| Kyiv | lb_listeners | 0 | 13 |  |  |  | 0 |
| Mahraganat | n_mb_tags | 0 | 20 |  |  |  | 0 |
| Mahraganat | n_mb_genres | 0 | 20 |  |  |  | 0 |
| Mahraganat | n_mb_relations | 0 | 20 |  |  |  | 0 |
| Mahraganat | n_wd_statements | 0 | 20 |  |  |  | 0 |
| Mahraganat | n_wiki_langs | 0 | 20 |  |  |  | 0 |
| Mahraganat | lb_n_similar | 0 | 20 |  |  |  | 0 |
| Mahraganat | deezer_fans | 0 | 20 |  |  |  | 0 |
| Mahraganat | lb_listeners | 0 | 20 |  |  |  | 0 |
| Neoperreo | n_mb_tags | 8 | 34 | 0.500 | 0 | 3.250 | 4 |
| Neoperreo | n_mb_genres | 8 | 34 | 0.500 | 0 | 2.250 | 4 |
| Neoperreo | n_mb_relations | 8 | 34 | 12 | 8.250 | 16.500 | 0 |
| Neoperreo | n_wd_statements | 5 | 34 | 40 | 34 | 80 | 0 |
| Neoperreo | n_wiki_langs | 5 | 34 | 8 | 2 | 15 | 1 |
| Neoperreo | lb_n_similar | 8 | 34 | 1 | 0 | 21.500 | 4 |
| Neoperreo | deezer_fans | 13 | 34 | 5972 | 792 | 13022 | 0 |
| Neoperreo | lb_listeners | 8 | 34 | 413.500 | 241 | 1574.500 | 0 |


## D. E2: labels and failure taxonomy


### D.1 Inventory size by source, language group and case (gold-A)

| case | source | labels | artists | broad_share | in_gold_b | relevant | languages |
|---|---|---|---|---|---|---|---|
| Amapiano | deezer_album_genre | 85 | 51 | 1 | 0 | 0 | 1 |
| Amapiano | mb_genre | 14 | 8 | 0.357 | 11 | 9 | 1 |
| Amapiano | mb_tag | 15 | 8 | 0.333 | 12 | 10 | 1 |
| Amapiano | wikidata_genre | 166 | 4 | 0.536 | 145 | 56 | 99 |
| Asian Underground | deezer_album_genre | 142 | 20 | 1 | 1 | 0 | 1 |
| Asian Underground | mb_genre | 68 | 12 | 0.544 | 9 | 2 | 1 |
| Asian Underground | mb_tag | 98 | 15 | 0.439 | 11 | 4 | 1 |
| Asian Underground | wikidata_genre | 3528 | 16 | 0.809 | 833 | 0 | 238 |
| Kyiv | deezer_album_genre | 48 | 13 | 1 | 2 | 0 | 1 |
| Kyiv | mb_genre | 4 | 4 | 1 | 3 | 0 | 1 |
| Kyiv | mb_tag | 4 | 4 | 1 | 3 | 0 | 1 |
| Mahraganat | deezer_album_genre | 36 | 8 | 1 | 0 | 0 | 1 |
| Neoperreo | deezer_album_genre | 229 | 28 | 1 | 16 | 0 | 1 |
| Neoperreo | mb_genre | 67 | 9 | 0.552 | 16 | 10 | 1 |
| Neoperreo | mb_tag | 90 | 9 | 0.444 | 17 | 10 | 1 |
| Neoperreo | wikidata_genre | 806 | 7 | 0.744 | 479 | 70 | 160 |


### D.2 Inventory coverage (artists with >= 1 label per source)

| case | deezer_album_genre | mb_genre | mb_tag | wikidata_genre | any | n |
|---|---|---|---|---|---|---|
| Amapiano | 51 | 8 | 8 | 4 | 51 | 68 |
| Asian Underground | 20 | 12 | 15 | 16 | 22 | 30 |
| Kyiv | 13 | 4 | 4 | 0 | 14 | 34 |
| Mahraganat | 8 | 0 | 0 | 0 | 8 | 19 |
| Neoperreo | 28 | 9 | 9 | 7 | 28 | 36 |


### D.3 Distinct labels per source, gold-A (all languages collapsed to the label string; top 60 per source)

**deezer_album_genre**

| label | artists | broad | relevant_for | cases |
|---|---|---|---|---|
| dance | 92 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| electro | 70 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| pop | 52 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| rap/hip hop | 42 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| musica latina | 29 | True | 0 | Amapiano, Kyiv, Neoperreo |
| reggaeton | 25 | True | 0 | Kyiv, Neoperreo |
| alternative | 24 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| rock | 17 | True | 0 | Asian Underground, Kyiv, Mahraganat, Neoperreo |
| techno/house | 17 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| musica africana | 14 | True | 0 | Amapiano, Asian Underground, Mahraganat, Neoperreo |
| r&b | 14 | True | 0 | Amapiano, Asian Underground, Kyiv, Mahraganat, Neoperreo |
| reggae | 13 | True | 0 | Amapiano, Asian Underground, Kyiv, Neoperreo |
| musica asiatica | 12 | True | 0 | Asian Underground, Kyiv, Neoperreo |
| film/videogiochi | 12 | True | 0 | Asian Underground, Kyiv, Neoperreo |
| colonne sonore | 10 | True | 0 | Asian Underground, Kyiv, Neoperreo |
| indie rock | 10 | True | 0 | Asian Underground, Kyiv, Mahraganat, Neoperreo |
| soul & funk | 9 | True | 0 | Amapiano, Asian Underground, Kyiv, Neoperreo |
| pop internazionale | 7 | True | 0 | Amapiano, Asian Underground, Mahraganat |
| indie pop | 7 | True | 0 | Asian Underground, Kyiv, Mahraganat, Neoperreo |
| musica indiana | 6 | True | 0 | Asian Underground |
| dancehall/ragga | 6 | True | 0 | Amapiano, Asian Underground, Neoperreo |
| trance | 5 | True | 0 | Kyiv, Mahraganat, Neoperreo |
| folk | 5 | True | 0 | Asian Underground, Kyiv, Neoperreo |
| bollywood | 5 | True | 0 | Asian Underground |
| musica brasiliana | 5 | True | 0 | Kyiv, Neoperreo |
| classica | 4 | True | 0 | Asian Underground, Kyiv, Mahraganat |
| cumbia | 3 | True | 0 | Neoperreo |
| indie pop/folk | 3 | True | 0 | Kyiv, Neoperreo |
| singer & songwriter | 3 | True | 0 | Asian Underground, Kyiv, Mahraganat |
| dubstep | 2 | True | 0 | Neoperreo |
| country | 2 | True | 0 | Kyiv, Mahraganat |
| salsa | 2 | True | 0 | Neoperreo |
| jazz | 2 | True | 0 | Asian Underground |
| bambini | 1 | True | 0 | Neoperreo |
| blues | 1 | True | 0 | Kyiv |
| dub | 1 | True | 0 | Asian Underground |
| electro pop/electro rock | 1 | True | 0 | Neoperreo |
| grime | 1 | True | 0 | Asian Underground |
| hard rock | 1 | True | 0 | Neoperreo |
| indie rock/pop rock | 1 | True | 0 | Neoperreo |
| opera | 1 | True | 0 | Mahraganat |
| r&b contemporaneo | 1 | True | 0 | Neoperreo |
| ska | 1 | True | 0 | Asian Underground |

**mb_genre**

| label | artists | broad | relevant_for | cases |
|---|---|---|---|---|
| electronic | 12 | True | 0 | Asian Underground, Neoperreo |
| neoperreo | 8 | False | 8 | Neoperreo |
| amapiano | 7 | False | 7 | Amapiano |
| hip hop | 7 | True | 0 | Asian Underground, Neoperreo |
| techno | 6 | True | 0 | Asian Underground, Kyiv, Neoperreo |
| house | 5 | True | 0 | Amapiano, Asian Underground, Neoperreo |
| reggaeton | 4 | True | 0 | Neoperreo |
| pop | 4 | True | 0 | Asian Underground, Neoperreo |
| dance | 3 | True | 0 | Asian Underground, Neoperreo |
| latin | 3 | True | 0 | Neoperreo |
| trap latino | 3 | True | 0 | Neoperreo |
| electronica | 3 | True | 0 | Asian Underground, Neoperreo |
| dancehall | 3 | False | 0 | Asian Underground, Neoperreo |
| r&b | 3 | True | 0 | Asian Underground, Neoperreo |
| trap | 3 | True | 0 | Asian Underground, Neoperreo |
| drum and bass | 3 | True | 0 | Asian Underground |
| electropop | 3 | False | 0 | Asian Underground, Neoperreo |
| grime | 2 | False | 0 | Asian Underground, Neoperreo |
| gqom | 2 | False | 2 | Amapiano |
| experimental | 2 | True | 0 | Asian Underground, Neoperreo |
| afrobeats | 2 | True | 0 | Amapiano |
| future bass | 2 | False | 0 | Neoperreo |
| pop rap | 2 | False | 0 | Asian Underground, Neoperreo |
| idm | 2 | True | 0 | Asian Underground, Neoperreo |
| trip hop | 2 | True | 0 | Asian Underground |
| world fusion | 2 | False | 1 | Asian Underground |
| industrial hip hop | 2 | False | 0 | Asian Underground, Neoperreo |
| dance-pop | 2 | True | 0 | Asian Underground, Neoperreo |
| downtempo | 2 | True | 0 | Asian Underground |
| contemporary r&b | 2 | True | 0 | Asian Underground, Neoperreo |
| club | 2 | True | 0 | Neoperreo |
| edm | 2 | True | 0 | Asian Underground, Neoperreo |
| bhangra | 1 | True | 0 | Asian Underground |
| alternative hip hop | 1 | False | 0 | Asian Underground |
| alternative dance | 1 | False | 0 | Asian Underground |
| afro house | 1 | True | 0 | Amapiano |
| avant-garde | 1 | False | 0 | Neoperreo |
| ambient house | 1 | False | 0 | Asian Underground |
| ambient | 1 | True | 0 | Neoperreo |
| alternative r&b | 1 | False | 0 | Neoperreo |
| alternative pop | 1 | False | 0 | Neoperreo |
| dark wave | 1 | False | 0 | Neoperreo |
| deconstructed club | 1 | False | 1 | Neoperreo |
| hyperpop | 1 | False | 0 | Neoperreo |
| guaracha | 1 | False | 0 | Neoperreo |
| filmi | 1 | False | 1 | Asian Underground |
| experimental hip hop | 1 | False | 0 | Asian Underground |
| electro | 1 | False | 0 | Asian Underground |
| electro latino | 1 | False | 0 | Neoperreo |
| experimental electronic | 1 | False | 0 | Neoperreo |
| dub | 1 | True | 0 | Asian Underground |
| cumbia | 1 | False | 0 | Neoperreo |
| contemporary christian | 1 | False | 0 | Asian Underground |
| christian hip hop | 1 | False | 0 | Asian Underground |
| classical | 1 | False | 0 | Asian Underground |
| breakbeat hardcore | 1 | False | 0 | Asian Underground |
| latin soul | 1 | False | 0 | Neoperreo |
| industrial | 1 | False | 1 | Neoperreo |
| indietronica | 1 | False | 0 | Asian Underground |
| progressive electronic | 1 | False | 0 | Neoperreo |

**mb_tag**

| label | artists | broad | relevant_for | cases |
|---|---|---|---|---|
| electronic | 12 | True | 0 | Asian Underground, Neoperreo |
| neoperreo | 8 | False | 8 | Neoperreo |
| hip hop | 7 | True | 0 | Asian Underground, Neoperreo |
| amapiano | 7 | False | 7 | Amapiano |
| techno | 6 | True | 0 | Asian Underground, Kyiv, Neoperreo |
| house | 5 | True | 0 | Amapiano, Asian Underground, Neoperreo |
| reggaeton | 4 | True | 0 | Neoperreo |
| pop | 4 | True | 0 | Asian Underground, Neoperreo |
| electropop | 3 | False | 0 | Asian Underground, Neoperreo |
| r&b | 3 | True | 0 | Asian Underground, Neoperreo |
| dancehall | 3 | False | 0 | Asian Underground, Neoperreo |
| drum and bass | 3 | True | 0 | Asian Underground |
| dance | 3 | True | 0 | Asian Underground, Neoperreo |
| electronica | 3 | True | 0 | Asian Underground, Neoperreo |
| latin | 3 | True | 0 | Neoperreo |
| trap latino | 3 | True | 0 | Neoperreo |
| trap | 3 | True | 0 | Asian Underground, Neoperreo |
| future bass | 2 | False | 0 | Neoperreo |
| soundtrack | 2 | False | 0 | Asian Underground |
| pop rap | 2 | False | 0 | Asian Underground, Neoperreo |
| desi | 2 | False | 0 | Asian Underground |
| indian | 2 | True | 0 | Asian Underground |
| gqom | 2 | False | 2 | Amapiano |
| edm | 2 | True | 0 | Asian Underground, Neoperreo |
| dance-pop | 2 | True | 0 | Asian Underground, Neoperreo |
| afrobeats | 2 | True | 0 | Amapiano |
| contemporary r&b | 2 | True | 0 | Asian Underground, Neoperreo |
| club | 2 | True | 0 | Neoperreo |
| downtempo | 2 | True | 0 | Asian Underground |
| experimental | 2 | True | 0 | Asian Underground, Neoperreo |
| idm | 2 | True | 0 | Asian Underground, Neoperreo |
| grime | 2 | False | 0 | Asian Underground, Neoperreo |
| industrial hip hop | 2 | False | 0 | Asian Underground, Neoperreo |
| world fusion | 2 | False | 1 | Asian Underground |
| trip hop | 2 | True | 0 | Asian Underground |
| ccm | 1 | False | 0 | Asian Underground |
| christian hip hop | 1 | False | 0 | Asian Underground |
| classical | 1 | False | 0 | Asian Underground |
| avant-pop | 1 | False | 0 | Neoperreo |
| avant-garde | 1 | False | 0 | Neoperreo |
| bhangra | 1 | True | 0 | Asian Underground |
| bass | 1 | True | 0 | Neoperreo |
| asian underground | 1 | False | 1 | Asian Underground |
| deconstructed club | 1 | False | 1 | Neoperreo |
| breakbeat hardcore | 1 | False | 0 | Asian Underground |
| british soul | 1 | False | 0 | Asian Underground |
| contemporary christian | 1 | False | 0 | Asian Underground |
| composers | 1 | False | 0 | Asian Underground |
| classic pop and rock | 1 | False | 0 | Asian Underground |
| asian | 1 | True | 0 | Asian Underground |
| argentine trap | 1 | False | 0 | Neoperreo |
| ambient house | 1 | False | 0 | Asian Underground |
| academy award winner | 1 | False | 0 | Asian Underground |
| afro house | 1 | True | 0 | Amapiano |
| alternative dance | 1 | False | 0 | Asian Underground |
| alternative hip hop | 1 | False | 0 | Asian Underground |
| alternative r&b | 1 | False | 0 | Neoperreo |
| alternative pop | 1 | False | 0 | Neoperreo |
| alternative reggaeton | 1 | False | 0 | Neoperreo |
| ambient | 1 | True | 0 | Neoperreo |

**wikidata_genre** (English labels)

| label | artists | broad | relevant_for | cases |
|---|---|---|---|---|
| neoperreo | 7 | False | 7 | Neoperreo |
| hip-hop | 5 | True | 0 | Asian Underground, Neoperreo |
| pop music | 4 | True | 0 | Asian Underground |
| reggaeton | 4 | True | 0 | Neoperreo |
| world music | 3 | True | 0 | Asian Underground |
| electronica | 3 | True | 0 | Asian Underground |
| bhangra | 3 | True | 0 | Asian Underground |
| amapiano | 2 | False | 2 | Amapiano |
| electronic music | 2 | True | 0 | Asian Underground |
| experimental music | 2 | True | 0 | Asian Underground, Neoperreo |
| latin trap | 2 | True | 0 | Neoperreo |
| pop rap | 2 | False | 0 | Asian Underground, Neoperreo |
| dance music | 2 | True | 0 | Asian Underground |
| alternative reggaeton | 1 | False | 0 | Neoperreo |
| alternative rock | 1 | True | 0 | Asian Underground |
| alternative hip-hop | 1 | False | 0 | Asian Underground |
| bhangragga | 1 | False | 0 | Asian Underground |
| carnatic music | 1 | False | 0 | Asian Underground |
| broken beat | 1 | False | 0 | Asian Underground |
| british soul | 1 | False | 0 | Asian Underground |
| electropop | 1 | False | 0 | Neoperreo |
| experimental hip-hop | 1 | False | 0 | Asian Underground |
| contemporary r&b | 1 | True | 0 | Asian Underground |
| electronic dance music | 1 | True | 0 | Asian Underground |
| classical music | 1 | False | 0 | Asian Underground |
| latin electronic music | 1 | False | 0 | Neoperreo |
| jazz house | 1 | False | 0 | Asian Underground |
| jazz | 1 | True | 0 | Asian Underground |
| indian classical music | 1 | False | 0 | Asian Underground |
| house music | 1 | True | 0 | Amapiano |
| folk-pop | 1 | False | 0 | Asian Underground |
| music of brittany | 1 | False | 0 | Amapiano |
| latin r&b | 1 | False | 0 | Neoperreo |
| pop rock | 1 | False | 0 | Asian Underground |
| latin pop | 1 | True | 0 | Neoperreo |
| ragga | 1 | False | 0 | Asian Underground |
| progressive rap | 1 | False | 0 | Asian Underground |
| soft rock | 1 | False | 0 | Asian Underground |
| techno | 1 | True | 0 | Asian Underground |
| trap music | 1 | True | 0 | Neoperreo |
| trip hop | 1 | True | 0 | Asian Underground |


### D.4 Outcome A, all populations

| population | case | n_artists | n_uncertain | n_labelled | k_relevant | outcome_A | ci_low | ci_high | k_relevant_all | outcome_A_over_all |
|---|---|---|---|---|---|---|---|---|---|---|
| goldA | Amapiano | 68 | 0 | 68 | 8 | 0.118 | 0.061 | 0.215 | 8 | 0.118 |
| goldA | Neoperreo | 36 | 0 | 36 | 11 | 0.306 | 0.180 | 0.469 | 11 | 0.306 |
| goldA | Kyiv | 34 | 19 | 15 | 0 | 0 | -0.000 | 0.204 | 0 | 0 |
| goldA | Asian Underground | 30 | 4 | 26 | 3 | 0.115 | 0.040 | 0.290 | 3 | 0.100 |
| goldA | Mahraganat | 19 | 1 | 18 | 0 | 0 | 0 | 0.176 | 0 | 0 |
| excluded | Amapiano | 8 | 7 | 1 | 0 | 0 | 0 | 0.793 | 0 | 0 |
| excluded | Neoperreo | 34 | 20 | 14 | 0 | 0 | 0 | 0.215 | 0 | 0 |
| excluded | Kyiv | 13 | 4 | 9 | 0 | 0 | 0 | 0.299 | 0 | 0 |
| excluded | Asian Underground | 16 | 10 | 6 | 1 | 0.167 | 0.030 | 0.564 | 1 | 0.062 |
| excluded | Mahraganat | 20 | 11 | 9 | 0 | 0 | 0 | 0.299 | 0 | 0 |
| confirmed | Amapiano | 32 | 0 | 32 | 8 | 0.250 | 0.133 | 0.421 | 8 | 0.250 |
| confirmed | Neoperreo | 23 | 0 | 23 | 11 | 0.478 | 0.292 | 0.670 | 11 | 0.478 |
| confirmed | Kyiv | 25 | 14 | 11 | 0 | 0 | 0.000 | 0.259 | 0 | 0 |
| confirmed | Asian Underground | 29 | 4 | 25 | 3 | 0.120 | 0.042 | 0.300 | 3 | 0.103 |
| confirmed | Mahraganat | 4 | 0 | 4 | 0 | 0 | 0 | 0.490 | 0 | 0 |


### D.5 Failure shares, all populations

| population | case | failure_class | k | n_failures | share_of_failures | share_of_labelled |
|---|---|---|---|---|---|---|
| goldA | Amapiano | colliding | 1 | 60 | 0.017 | 0.015 |
| goldA | Amapiano | untranslated | 0 | 60 | 0 | 0 |
| goldA | Amapiano | coarse | 42 | 60 | 0.700 | 0.618 |
| goldA | Amapiano | absent | 17 | 60 | 0.283 | 0.250 |
| goldA | Neoperreo | colliding | 1 | 25 | 0.040 | 0.028 |
| goldA | Neoperreo | untranslated | 0 | 25 | 0 | 0 |
| goldA | Neoperreo | coarse | 16 | 25 | 0.640 | 0.444 |
| goldA | Neoperreo | absent | 8 | 25 | 0.320 | 0.222 |
| goldA | Kyiv | colliding | 0 | 15 | 0 | 0 |
| goldA | Kyiv | untranslated | 0 | 15 | 0 | 0 |
| goldA | Kyiv | coarse | 8 | 15 | 0.533 | 0.533 |
| goldA | Kyiv | absent | 7 | 15 | 0.467 | 0.467 |
| goldA | Asian Underground | colliding | 11 | 23 | 0.478 | 0.423 |
| goldA | Asian Underground | untranslated | 0 | 23 | 0 | 0 |
| goldA | Asian Underground | coarse | 7 | 23 | 0.304 | 0.269 |
| goldA | Asian Underground | absent | 5 | 23 | 0.217 | 0.192 |
| goldA | Mahraganat | colliding | 0 | 18 | 0 | 0 |
| goldA | Mahraganat | untranslated | 0 | 18 | 0 | 0 |
| goldA | Mahraganat | coarse | 7 | 18 | 0.389 | 0.389 |
| goldA | Mahraganat | absent | 11 | 18 | 0.611 | 0.611 |
| excluded | Amapiano | colliding | 0 | 1 | 0 | 0 |
| excluded | Amapiano | untranslated | 0 | 1 | 0 | 0 |
| excluded | Amapiano | coarse | 0 | 1 | 0 | 0 |
| excluded | Amapiano | absent | 1 | 1 | 1 | 1 |
| excluded | Neoperreo | colliding | 2 | 14 | 0.143 | 0.143 |
| excluded | Neoperreo | untranslated | 0 | 14 | 0 | 0 |
| excluded | Neoperreo | coarse | 7 | 14 | 0.500 | 0.500 |
| excluded | Neoperreo | absent | 5 | 14 | 0.357 | 0.357 |
| excluded | Kyiv | colliding | 0 | 9 | 0 | 0 |
| excluded | Kyiv | untranslated | 0 | 9 | 0 | 0 |
| excluded | Kyiv | coarse | 0 | 9 | 0 | 0 |
| excluded | Kyiv | absent | 9 | 9 | 1 | 1 |
| excluded | Asian Underground | colliding | 1 | 5 | 0.200 | 0.167 |
| excluded | Asian Underground | untranslated | 0 | 5 | 0 | 0 |
| excluded | Asian Underground | coarse | 2 | 5 | 0.400 | 0.333 |
| excluded | Asian Underground | absent | 2 | 5 | 0.400 | 0.333 |
| excluded | Mahraganat | colliding | 0 | 9 | 0 | 0 |
| excluded | Mahraganat | untranslated | 0 | 9 | 0 | 0 |
| excluded | Mahraganat | coarse | 0 | 9 | 0 | 0 |
| excluded | Mahraganat | absent | 9 | 9 | 1 | 1 |
| confirmed | Amapiano | colliding | 1 | 24 | 0.042 | 0.031 |
| confirmed | Amapiano | untranslated | 0 | 24 | 0 | 0 |
| confirmed | Amapiano | coarse | 21 | 24 | 0.875 | 0.656 |
| confirmed | Amapiano | absent | 2 | 24 | 0.083 | 0.062 |
| confirmed | Neoperreo | colliding | 1 | 12 | 0.083 | 0.043 |
| confirmed | Neoperreo | untranslated | 0 | 12 | 0 | 0 |
| confirmed | Neoperreo | coarse | 11 | 12 | 0.917 | 0.478 |
| confirmed | Neoperreo | absent | 0 | 12 | 0 | 0 |
| confirmed | Kyiv | colliding | 0 | 11 | 0 | 0 |
| confirmed | Kyiv | untranslated | 0 | 11 | 0 | 0 |
| confirmed | Kyiv | coarse | 7 | 11 | 0.636 | 0.636 |
| confirmed | Kyiv | absent | 4 | 11 | 0.364 | 0.364 |
| confirmed | Asian Underground | colliding | 11 | 22 | 0.500 | 0.440 |
| confirmed | Asian Underground | untranslated | 0 | 22 | 0 | 0 |
| confirmed | Asian Underground | coarse | 6 | 22 | 0.273 | 0.240 |
| confirmed | Asian Underground | absent | 5 | 22 | 0.227 | 0.200 |
| confirmed | Mahraganat | colliding | 0 | 4 | 0 | 0 |
| confirmed | Mahraganat | untranslated | 0 | 4 | 0 | 0 |
| confirmed | Mahraganat | coarse | 4 | 4 | 1 | 1 |
| confirmed | Mahraganat | absent | 0 | 4 | 0 | 0 |


### D.6 Every relevant label found (gold-A)

| artist_id | name | case | source | language | label | qid |
|---|---|---|---|---|---|---|
| AMA-013 | De Mthuda | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-013 | De Mthuda | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-015 | DJ Maphorisa | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-015 | DJ Maphorisa | Amapiano | mb_tag | und | gqom | Q29973057 |
| AMA-015 | DJ Maphorisa | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-015 | DJ Maphorisa | Amapiano | mb_genre | en | gqom | Q29973057 |
| AMA-018 | Dlala Thukzin | Amapiano | mb_tag | und | afro tech | Q123413364 |
| AMA-018 | Dlala Thukzin | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-018 | Dlala Thukzin | Amapiano | mb_tag | und | gqom | Q29973057 |
| AMA-018 | Dlala Thukzin | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-018 | Dlala Thukzin | Amapiano | mb_genre | en | gqom | Q29973057 |
| AMA-020 | Focalistic | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-020 | Focalistic | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-024 | Kabza De Small | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-024 | Kabza De Small | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-049 | Samthing Soweto | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-049 | Samthing Soweto | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | en | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | ru | амапиано | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | zu | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | fr | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | sw | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | ca | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | tn | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | he | אמאפיאנו | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | ja | アマピアノ | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | es | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | de | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | nl | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | az | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | pl | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | cs | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | csb | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | sk | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | szl | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | st | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | tr | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | it | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | ss | Amapiyano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | ig | amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | fa | آماپیانو | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | pt | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | pt-br | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | af | Amapiano | Q85741139 |
| AMA-065 | Uncle Waffles | Amapiano | wikidata_genre | xh | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | mb_tag | und | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | mb_genre | en | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | en | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | ru | амапиано | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | zu | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | fr | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | sw | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | ca | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | tn | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | he | אמאפיאנו | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | ja | アマピアノ | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | es | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | de | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | nl | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | az | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | pl | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | cs | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | csb | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | sk | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | szl | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | st | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | tr | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | it | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | ss | Amapiyano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | ig | amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | fa | آماپیانو | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | pt | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | pt-br | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | af | Amapiano | Q85741139 |
| AMA-068 | Zee Nxumalo | Amapiano | wikidata_genre | xh | Amapiano | Q85741139 |
| ASI-002 | A. R. Rahman | Asian Underground | mb_tag | und | film score | Q492264 |
| ASI-002 | A. R. Rahman | Asian Underground | mb_tag | und | filmi | Q6942022 |
| ASI-002 | A. R. Rahman | Asian Underground | mb_genre | en | filmi | Q6942022 |
| ASI-013 | Fun-Da-Mental | Asian Underground | mb_tag | und | world fusion | Q4020968 |
| ASI-013 | Fun-Da-Mental | Asian Underground | mb_genre | en | world fusion | Q4020968 |
| ASI-021 | Nitin Sawhney | Asian Underground | mb_tag | und | asian underground | Q1976128 |
| NEO-001 | Arca | Neoperreo | mb_tag | und | industrial | Q487965 |
| NEO-001 | Arca | Neoperreo | mb_tag | und | deconstructed club | Q96376113 |
| NEO-001 | Arca | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | mb_genre | en | deconstructed club | Q96376113 |
| NEO-001 | Arca | Neoperreo | mb_genre | en | industrial | Q487965 |
| NEO-001 | Arca | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-001 | Arca | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-002 | Bad Gyal | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-003 | Bellakath | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-011 | Isabella Lovestory | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-014 | Kelman Duran | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |
| NEO-017 | La Favi | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-017 | La Favi | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-018 | La Goony Chonga | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |
| NEO-023 | Ms Nina | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-023 | Ms Nina | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-029 | Six Sex | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-029 | Six Sex | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-031 | Taichu | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-031 | Taichu | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | mb_tag | und | neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | mb_genre | en | neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | en | neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | pt | Neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | es | neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | sl | neopereo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | ca | neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | ja | ネオペレオ | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | uk | Неоперрео | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | he | נאופרראו | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | fr | Neoperreo | Q96395212 |
| NEO-034 | Tomasa del Real | Neoperreo | wikidata_genre | gl | neoperreo | Q96395212 |


### D.7 Colliding labels (readable, non-broad, not in gold-B), per artist

| artist_id | name | case | colliding_labels | gold_b |
|---|---|---|---|---|
| AMA-061 | TitoM | Amapiano | bretagne'da müzik; bretainiako musika; bretaňská hudba; bretonische musik; bretonska glasba; ceol na briotáine; cerddoriaeth lydewig; music of brittany; musik i bretagne; musique bretonne; muziko de bretonio; música bretona | amapiano |
| ASI-004 | Ananda Shankar | Asian Underground | psychedelic; raga rock | Asian Underground |
| ASI-005 | Apache Indian | Asian Underground | bhangragga; ragga; raggamuffin; рага; рагга; раґґа; ראגמאפין; रग्गा; รักก้า; რაგა; ᱨᱟᱜᱜᱟ; ラガマフィン | Asian Underground |
| ASI-006 | Asian Dub Foundation | Asian Underground | rapcore; repkerna muziko; repkor; repkors; рап кор; репкор; рэпкор; ראפקור; راب كور; แร็ปคอร์; ラップコア; 랩코어 | drum and bass; Asian Underground; dub; Ragga jungle |
| ASI-009 | Black Star Liner | Asian Underground | ambient house; reggae; south asian music; worldbeat | Asian Underground; dub; dance music |
| ASI-015 | Jay Sean | Asian Underground | british soul; britisk soul; electropop; i̇ngiliz soul; британский соул; מוזיקת נשמה בריטית; ブリティッシュソウル | Hip hop; Asian Underground; Contemporary R&B; Bhangra; Bhangra-R&B fusion |
| ASI-019 | M.I.A. | Asian Underground | alternatieve hiphop; alternatif hip-hop; alternativ hip hop; alternativ hip-hop; alternativ hiphop; alternativa hiphopo; alternative dance; alternative hip hop; alternative hip-hop; alternativni hiphop; alternativní hip-hop; alternatyvus hiphopas | Asian Underground |
| ASI-023 | Panjabi MC | Asian Underground | punjabi | jungle; Asian Underground; bhangra |
| ASI-025 | Rishi Rich | Asian Underground | hip hop rnb and dance hall | Asian Underground; Bhangra; Asian-R&B fusion |
| ASI-026 | State of Bengal | Asian Underground | desi | jungle; drum and bass; Asian Underground; Electronic |
| ASI-027 | Swami | Asian Underground | desi; electro | world music; bhangra; electronic music; British bhangra |
| ASI-029 | TJ Rehmi | Asian Underground | pop/rock | Asian Underground |
| ASI-X03 | James Asher | Asian Underground | production music | Asian Underground |
| NEO-026 | Rosa Pistola | Neoperreo | 3ball; cumbia; cumbiaton; guaracha; tribal | Neoperreo |
| NEO-X21 | Maldy | Neoperreo | latin urban | neoperreo |
| NEO-X22 | NATTI NATASHA | Neoperreo | alternativ reggaeton; alternativ reqqi; alternative reggaeton; latin urban; reggaeton alternatif; reggaeton alternatiu; reggaeton alternativo; reggaeton alternativu; reguetón alternativo; רגאטון אלטרנטיבי; 另類雷鬼頓 | neoperreo |


### D.8 Per-artist E2 outcomes, all 278 artists

| artist_id | name | case | gold_a | id_status | status | n_labels | n_specific | has_relevant_label | failure_class | relevant_sources | n_labels_oov |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AMA-001 | 2Point1 | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-002 | 2wobunnies | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-003 | Aymos | Amapiano | Y | confirmed | labelled | 2 | 0 |  | coarse |  | 2 |
| AMA-004 | Babalwa M | Amapiano | Y | candidate | labelled | 2 | 0 |  | coarse |  | 2 |
| AMA-005 | Bassie | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-006 | Busta 929 | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-007 | Ceeka RSA | Amapiano | Y | confirmed | labelled | 3 | 0 |  | coarse |  | 3 |
| AMA-008 | Ch'cco | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-009 | Costa Titch | Amapiano | Y | candidate | labelled | 5 | 0 |  | coarse |  | 5 |
| AMA-010 | Cyfred | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-011 | Daliwonga | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-012 | DBN Gogo | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-013 | De Mthuda | Amapiano | Y | confirmed | labelled | 3 | 2 | Y |  | mb_genre;mb_tag | 3 |
| AMA-014 | DJ Jaivane | Amapiano | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| AMA-015 | DJ Maphorisa | Amapiano | Y | confirmed | labelled | 103 | 4 | Y |  | mb_genre;mb_tag | 97 |
| AMA-016 | DJ Stokie | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-017 | DJ Tshegu | Amapiano | Y | not_found | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-018 | Dlala Thukzin | Amapiano | Y | confirmed | labelled | 8 | 5 | Y |  | mb_genre;mb_tag | 6 |
| AMA-019 | Felo Le Tee | Amapiano | Y | confirmed | labelled | 3 | 0 |  | coarse |  | 3 |
| AMA-020 | Focalistic | Amapiano | Y | confirmed | labelled | 4 | 2 | Y |  | mb_genre;mb_tag | 4 |
| AMA-021 | Gaba Cannal | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-022 | HarryCane | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-023 | Juls | Amapiano | Y | confirmed | labelled | 8 | 0 |  | coarse |  | 8 |
| AMA-024 | Kabza De Small | Amapiano | Y | confirmed | labelled | 3 | 2 | Y |  | mb_genre;mb_tag | 3 |
| AMA-025 | Kamo Mphela | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-026 | Kelvin Momo | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-027 | Khalil Harrison | Amapiano | Y | candidate | labelled | 4 | 0 |  | coarse |  | 4 |
| AMA-028 | King Monada | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-029 | KMAT | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-030 | Kwiish SA | Amapiano | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| AMA-031 | Lady Amar | Amapiano | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| AMA-032 | Major League DJz | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-033 | Mas Musiq | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-034 | MaWhoo | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-035 | Megadrumz | Amapiano | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| AMA-036 | Mellow | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-037 | MFR Souls | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-038 | Mr JazziQ | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-039 | Mr Pilato | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-040 | Murumba Pitch | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-041 | Myztro | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-042 | Ntate Stunna | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-043 | Oscar Mbo | Amapiano | Y | candidate | labelled | 2 | 0 |  | coarse |  | 2 |
| AMA-044 | Oskido | Amapiano | Y | candidate | labelled | 3 | 0 |  | coarse |  | 3 |
| AMA-045 | Pabi Cooper | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-046 | Pcee | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-047 | Royal Musiq | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-048 | Sam Deep | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-049 | Samthing Soweto | Amapiano | Y | confirmed | labelled | 5 | 2 | Y |  | mb_genre;mb_tag | 5 |
| AMA-050 | Scorpion Kings | Amapiano | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| AMA-051 | Scotts Maphuma | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-052 | Semi Tee | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-053 | Sfarzo Rtee | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-054 | Sha Sha | Amapiano | Y | candidate | labelled | 3 | 0 |  | coarse |  | 3 |
| AMA-055 | Shakes | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-056 | Shaunmusiq | Amapiano | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-057 | Sho Madjozi | Amapiano | Y | candidate | labelled | 2 | 0 |  | coarse |  | 2 |
| AMA-058 | Soweto's Finest | Amapiano | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| AMA-059 | Stixx | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-060 | TeepeeMassoxs | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-061 | TitoM | Amapiano | Y | confirmed | labelled | 22 | 21 |  | colliding |  | 21 |
| AMA-062 | TNK MusiQ | Amapiano | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-063 | Tyler ICU | Amapiano | Y | confirmed | labelled | 4 | 0 |  | coarse |  | 4 |
| AMA-064 | uLazi | Amapiano | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| AMA-065 | Uncle Waffles | Amapiano | Y | confirmed | labelled | 29 | 28 | Y |  | wikidata_genre | 29 |
| AMA-066 | Vigro Deep | Amapiano | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| AMA-067 | Young Stunna | Amapiano | Y | confirmed | labelled | 2 | 0 |  | coarse |  | 2 |
| AMA-068 | Zee Nxumalo | Amapiano | Y | confirmed | labelled | 31 | 30 | Y |  | mb_genre;mb_tag;wikidata_genre | 31 |
| ASI-001 | 4 Hero | Asian Underground | Y | confirmed | uncertain | 154 | 19 |  |  |  | 143 |
| ASI-002 | A. R. Rahman | Asian Underground | Y | confirmed | labelled | 1095 | 471 | Y |  | mb_genre;mb_tag | 1049 |
| ASI-003 | Amar | Asian Underground | Y | confirmed | labelled | 145 | 0 |  | coarse |  | 143 |
| ASI-004 | Ananda Shankar | Asian Underground | Y | confirmed | labelled | 103 | 4 |  | colliding |  | 95 |
| ASI-005 | Apache Indian | Asian Underground | Y | confirmed | labelled | 51 | 38 |  | colliding |  | 49 |
| ASI-006 | Asian Dub Foundation | Asian Underground | Y | confirmed | labelled | 98 | 29 |  | colliding |  | 89 |
| ASI-007 | Badmarsh | Asian Underground | Y | confirmed | labelled | 61 | 0 |  | coarse |  | 56 |
| ASI-008 | Bandish Projekt | Asian Underground | Y | candidate | labelled | 14 | 0 |  | coarse |  | 14 |
| ASI-009 | Black Star Liner | Asian Underground | Y | confirmed | labelled | 96 | 7 |  | colliding |  | 76 |
| ASI-010 | DJ Vix | Asian Underground | Y | confirmed | labelled | 37 | 0 |  | coarse |  | 37 |
| ASI-011 | Dum Dum Project | Asian Underground | Y | confirmed | labelled | 2 | 0 |  | coarse |  | 2 |
| ASI-012 | Equal I | Asian Underground | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-013 | Fun-Da-Mental | Asian Underground | Y | confirmed | labelled | 155 | 3 | Y |  | mb_genre;mb_tag | 145 |
| ASI-014 | Future Soundz of India | Asian Underground | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-015 | Jay Sean | Asian Underground | Y | confirmed | labelled | 452 | 9 |  | colliding |  | 427 |
| ASI-016 | Joi | Asian Underground | Y | confirmed | labelled | 16 | 0 |  | coarse |  | 15 |
| ASI-017 | Juttla | Asian Underground | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| ASI-018 | Kingsuk Biswas | Asian Underground | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| ASI-019 | M.I.A. | Asian Underground | Y | confirmed | labelled | 688 | 156 |  | colliding |  | 624 |
| ASI-020 | Mo Magic | Asian Underground | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| ASI-021 | Nitin Sawhney | Asian Underground | Y | confirmed | labelled | 219 | 18 | Y |  | mb_tag | 200 |
| ASI-022 | Osmani Soundz | Asian Underground | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-023 | Panjabi MC | Asian Underground | Y | confirmed | labelled | 76 | 1 |  | colliding |  | 67 |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| ASI-025 | Rishi Rich | Asian Underground | Y | confirmed | labelled | 14 | 1 |  | colliding |  | 14 |
| ASI-026 | State of Bengal | Asian Underground | Y | confirmed | labelled | 149 | 1 |  | colliding |  | 147 |
| ASI-027 | Swami | Asian Underground | Y | confirmed | labelled | 197 | 3 |  | colliding |  | 190 |
| ASI-028 | Talvin Singh | Asian Underground | Y | confirmed | labelled | 6 | 0 |  | coarse |  | 6 |
| ASI-029 | TJ Rehmi | Asian Underground | Y | confirmed | labelled | 8 | 1 |  | colliding |  | 6 |
| ASI-030 | Uzma | Asian Underground | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| KYI-001 | Andriy Kostyukov | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-002 | Biøs | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-003 | Bodro | Kyiv | Y | confirmed | uncertain | 4 | 0 |  |  |  | 4 |
| KYI-004 | Borys | Kyiv | Y | candidate | uncertain | 0 | 0 |  |  |  |  |
| KYI-005 | Chaosy | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-006 | D.Dan | Kyiv | Y | confirmed | uncertain | 4 | 0 |  |  |  | 4 |
| KYI-007 | Demian Feriy | Kyiv | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| KYI-008 | Distortion (UA) | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-009 | DJ Tool | Kyiv | Y | confirmed | labelled | 6 | 0 |  | coarse |  | 4 |
| KYI-010 | Ezy | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-011 | Gael | Kyiv | Y | confirmed | labelled | 20 | 0 |  | coarse |  | 20 |
| KYI-012 | Hanna Svirska | Kyiv | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| KYI-013 | Incorrect Waves | Kyiv | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| KYI-014 | John Object | Kyiv | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| KYI-015 | Julia Govor | Kyiv | Y | confirmed | uncertain | 2 | 0 |  |  |  | 0 |
| KYI-016 | Katarina Gryvul | Kyiv | Y | confirmed | uncertain | 2 | 0 |  |  |  | 2 |
| KYI-017 | Koloah | Kyiv | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-018 | Lectromagnetique | Kyiv | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-019 | Lostlojic | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-020 | Louwave | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-021 | Maryana Klochko | Kyiv | Y | confirmed | uncertain | 3 | 0 |  |  |  | 3 |
| KYI-022 | Nastya Vogan | Kyiv | Y | confirmed | labelled | 3 | 0 |  | coarse |  | 1 |
| KYI-023 | Oleksii Podat | Kyiv | Y | candidate | labelled | 2 | 0 |  | coarse |  | 2 |
| KYI-024 | Omon Breaker | Kyiv | Y | confirmed | labelled | 0 | 0 |  | absent |  |  |
| KYI-025 | Poly Chain | Kyiv | Y | candidate | uncertain | 0 | 0 |  |  |  |  |
| KYI-026 | Potreba | Kyiv | Y | candidate | uncertain | 0 | 0 |  |  |  |  |
| KYI-027 | Radiant Futur | Kyiv | Y | candidate | uncertain | 0 | 0 |  |  |  |  |
| KYI-028 | Recid | Kyiv | Y | confirmed | labelled | 3 | 0 |  | coarse |  | 1 |
| KYI-029 | Spekulant | Kyiv | Y | confirmed | uncertain | 0 | 0 |  |  |  |  |
| KYI-030 | Stanislav Tolkachev | Kyiv | Y | confirmed | uncertain | 3 | 0 |  |  |  | 3 |
| KYI-031 | Tofudj | Kyiv | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-032 | Ujif Notfound | Kyiv | Y | confirmed | labelled | 2 | 0 |  | coarse |  | 2 |
| KYI-033 | Voin Oruwu | Kyiv | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| KYI-034 | Wulffius | Kyiv | Y | candidate | uncertain | 0 | 0 |  |  |  |  |
| MAH-001 | 3enba | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-002 | Abyusif | Mahraganat | Y | not_found | labelled | 4 | 0 |  | coarse |  | 4 |
| MAH-003 | Amr Haha | Mahraganat | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-004 | DJ Figo | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-005 | DJ Totti | Mahraganat | Y | candidate | uncertain | 10 | 0 |  |  |  | 10 |
| MAH-006 | El Dakhlaweya | Mahraganat | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-007 | El Madfaagya | Mahraganat | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-008 | El Sawareekh | Mahraganat | Y | not_found | labelled | 4 | 0 |  | coarse |  | 4 |
| MAH-009 | Filo | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-010 | Hamo Bika | Mahraganat | Y | candidate | labelled | 1 | 0 |  | coarse |  | 1 |
| MAH-011 | Hassan Shakosh | Mahraganat | Y | confirmed | labelled | 4 | 0 |  | coarse |  | 4 |
| MAH-012 | Mohamed Ramadan | Mahraganat | Y | confirmed | labelled | 8 | 0 |  | coarse |  | 8 |
| MAH-013 | Oka | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-014 | Oka W Ortega | Mahraganat | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-015 | Omar Kamal | Mahraganat | Y | confirmed | labelled | 1 | 0 |  | coarse |  | 1 |
| MAH-016 | Ortega | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-017 | Rozzma | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-018 | Sadat | Mahraganat | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-019 | Wegz | Mahraganat | Y | confirmed | labelled | 4 | 0 |  | coarse |  | 4 |
| NEO-001 | Arca | Neoperreo | Y | confirmed | labelled | 126 | 38 | Y |  | mb_genre;mb_tag;wikidata_genre | 98 |
| NEO-002 | Bad Gyal | Neoperreo | Y | confirmed | labelled | 108 | 14 | Y |  | mb_genre;mb_tag;wikidata_genre | 101 |
| NEO-003 | Bellakath | Neoperreo | Y | confirmed | labelled | 90 | 24 | Y |  | mb_genre;mb_tag;wikidata_genre | 87 |
| NEO-004 | Charly Gynn | Neoperreo | Y | candidate | labelled | 10 | 0 |  | coarse |  | 10 |
| NEO-005 | cherry chola | Neoperreo | Y | confirmed | labelled | 11 | 0 |  | coarse |  | 11 |
| NEO-006 | Chico Sonido | Neoperreo | Y | confirmed | labelled | 10 | 0 |  | coarse |  | 10 |
| NEO-007 | Dinamarca | Neoperreo | Y | confirmed | labelled | 8 | 0 |  | coarse |  | 8 |
| NEO-008 | DJ Sustancia | Neoperreo | Y | confirmed | labelled | 6 | 0 |  | coarse |  | 6 |
| NEO-009 | El Plvybxy | Neoperreo | Y | candidate | labelled | 10 | 0 |  | coarse |  | 10 |
| NEO-010 | Florentino | Neoperreo | Y | confirmed | labelled | 11 | 0 |  | coarse |  | 11 |
| NEO-011 | Isabella Lovestory | Neoperreo | Y | confirmed | labelled | 263 | 135 | Y |  | wikidata_genre | 247 |
| NEO-012 | Jace Kimura | Neoperreo | Y | not_found | labelled | 0 | 0 |  | absent |  |  |
| NEO-013 | Jamez Manuel | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-014 | Kelman Duran | Neoperreo | Y | confirmed | labelled | 14 | 10 | Y |  | wikidata_genre | 14 |
| NEO-015 | Khaled | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-016 | King Doudou | Neoperreo | Y | candidate | labelled | 9 | 0 |  | coarse |  | 9 |
| NEO-017 | La Favi | Neoperreo | Y | confirmed | labelled | 38 | 16 | Y |  | mb_genre;mb_tag | 20 |
| NEO-018 | La Goony Chonga | Neoperreo | Y | confirmed | labelled | 296 | 10 | Y |  | wikidata_genre | 288 |
| NEO-019 | La Zowi | Neoperreo | Y | confirmed | labelled | 13 | 0 |  | coarse |  | 13 |
| NEO-020 | lila sky | Neoperreo | Y | confirmed | labelled | 10 | 0 |  | coarse |  | 10 |
| NEO-021 | Lizz | Neoperreo | Y | confirmed | labelled | 14 | 0 |  | coarse |  | 14 |
| NEO-022 | MC Buzz | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-023 | Ms Nina | Neoperreo | Y | confirmed | labelled | 12 | 2 | Y |  | mb_genre;mb_tag | 10 |
| NEO-024 | Paul Marmota | Neoperreo | Y | candidate | labelled | 9 | 0 |  | coarse |  | 9 |
| NEO-025 | Rosa Perreo | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-026 | Rosa Pistola | Neoperreo | Y | confirmed | labelled | 22 | 7 |  | colliding |  | 16 |
| NEO-027 | Sasha Sathya | Neoperreo | Y | confirmed | labelled | 5 | 0 |  | coarse |  | 5 |
| NEO-028 | Sassyggirl | Neoperreo | Y | confirmed | labelled | 7 | 0 |  | coarse |  | 7 |
| NEO-029 | Six Sex | Neoperreo | Y | confirmed | labelled | 12 | 2 | Y |  | mb_genre;mb_tag | 8 |
| NEO-030 | Somadamantina | Neoperreo | Y | candidate | labelled | 7 | 0 |  | coarse |  | 7 |
| NEO-031 | Taichu | Neoperreo | Y | confirmed | labelled | 37 | 13 | Y |  | mb_genre;mb_tag | 19 |
| NEO-032 | Talisto | Neoperreo | Y | confirmed | labelled | 4 | 0 |  | coarse |  | 4 |
| NEO-033 | TECH GRL | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-034 | Tomasa del Real | Neoperreo | Y | confirmed | labelled | 30 | 15 | Y |  | mb_genre;mb_tag;wikidata_genre | 23 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-036 | Yung Beef | Neoperreo | Y | candidate | labelled | 0 | 0 |  | absent |  |  |
| AMA-X01 | Blacko SA | Amapiano |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| AMA-X02 | DJ Stoks | Amapiano |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| AMA-X03 | Enny Man Da Guitar | Amapiano |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| AMA-X04 | Khathapillar | Amapiano |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| AMA-X05 | Mariechan | Amapiano |  | confirmed | uncertain | 0 | 0 |  |  |  |  |
| AMA-X06 | SLY. | Amapiano |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| AMA-X07 | The Therapist | Amapiano |  | candidate | uncertain | 1 | 0 |  |  |  | 1 |
| AMA-X08 | Vetkuk | Amapiano |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| ASI-X01 | Bhangra Knights | Asian Underground |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| ASI-X02 | Cornershop | Asian Underground |  | confirmed | labelled | 102 | 6 | Y |  | mb_tag | 94 |
| ASI-X03 | James Asher | Asian Underground |  | confirmed | labelled | 18 | 2 |  | colliding |  | 18 |
| ASI-X04 | Kwanzaa Posse | Asian Underground |  | confirmed | uncertain | 4 | 0 |  |  |  | 4 |
| ASI-X05 | Lelonek | Asian Underground |  | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-X06 | Maad Ethics | Asian Underground |  | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-X07 | Marco Polo Cecere | Asian Underground |  | confirmed | uncertain | 2 | 0 |  |  |  | 2 |
| ASI-X08 | Mykel Angel | Asian Underground |  | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-X09 | Orchestral World Groove | Asian Underground |  | confirmed | labelled | 0 | 0 |  | absent |  |  |
| ASI-X10 | Shazia Manzoor | Asian Underground |  | confirmed | uncertain | 7 | 0 |  |  |  | 7 |
| ASI-X11 | ShivaNova | Asian Underground |  | confirmed | labelled | 1 | 0 |  | coarse |  | 0 |
| ASI-X12 | Sister India | Asian Underground |  | confirmed | labelled | 0 | 0 |  | absent |  |  |
| ASI-X13 | The Milky Bar Kid | Asian Underground |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| ASI-X14 | Trellis | Asian Underground |  | confirmed | uncertain | 0 | 0 |  |  |  |  |
| ASI-X15 | Viragi | Asian Underground |  | confirmed | labelled | 2 | 0 |  | coarse |  | 2 |
| ASI-X16 | Zeb | Asian Underground |  | confirmed | uncertain | 17 | 0 |  |  |  | 15 |
| KYI-X01 | Alex Schultz | Kyiv |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-X02 | Bakunn | Kyiv |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| KYI-X03 | Danilenko | Kyiv |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-X04 | E03 | Kyiv |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-X05 | Genetica | Kyiv |  | candidate | uncertain | 4 | 0 |  |  |  | 4 |
| KYI-X06 | Gulaev | Kyiv |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| KYI-X07 | Hatroneli (Mitya Ostudinov) | Kyiv |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| KYI-X08 | Ostap Oleksyn | Kyiv |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-X09 | Pogulyay | Kyiv |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| KYI-X10 | Raavel | Kyiv |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| KYI-X11 | Sider | Kyiv |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| KYI-X12 | Vitalii Shevchenko | Kyiv |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| KYI-X13 | Алексей Быстрый | Kyiv |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X01 | Abosahar | Mahraganat |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| MAH-X02 | ABW ALshW8 - FRSKA - ASTRIW - KABW TWZI3 ABW ALshW8 | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X03 | Awad El Doukhy | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X04 | Benzima | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X05 | Bonbony | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X06 | El Mokh | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X07 | Fiftyano Beats | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X08 | Hantbaks | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X09 | Hoda Nasser | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X10 | Khaled Maykal | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X11 | Liqid | Mahraganat |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| MAH-X12 | Mafia El Avatar02 | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X13 | Monika X Umi | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X14 | Muqata'a | Mahraganat |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| MAH-X15 | Ngom | Mahraganat |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-X16 | Org Osama El Soger | Mahraganat |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| MAH-X17 | Ramy Blazin | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X18 | Team Matbaa | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| MAH-X19 | The Synaptik | Mahraganat |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| MAH-X20 | حسن البرنس | Mahraganat |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| NEO-X01 | Babydoll | Neoperreo |  | candidate | uncertain | 12 | 0 |  |  |  | 12 |
| NEO-X02 | Bruno LC | Neoperreo |  | candidate | uncertain | 8 | 0 |  |  |  | 8 |
| NEO-X03 | Caleb Calloway | Neoperreo |  | confirmed | uncertain | 9 | 0 |  |  |  | 7 |
| NEO-X04 | Cloroformo | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X05 | Coral Casino | Neoperreo |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-X06 | Damelove | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X07 | Deprerreo | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X08 | El Jordan 23 | Neoperreo |  | confirmed | labelled | 3 | 0 |  | coarse |  | 3 |
| NEO-X09 | Esa Mi Pau | Neoperreo |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| NEO-X10 | Eurowitch | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X11 | Future Angel | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X12 | Jhon Tara | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X13 | Jossie A | Neoperreo |  | candidate | labelled | 4 | 0 |  | coarse |  | 4 |
| NEO-X14 | K.HOLE KARDASHIAN PACK | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X15 | Kelvin T | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X16 | Kinder Malo | Neoperreo |  | candidate | labelled | 7 | 0 |  | coarse |  | 7 |
| NEO-X17 | La Albany | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X18 | La Cebolla | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X19 | Las Sucias | Neoperreo |  | confirmed | labelled | 0 | 0 |  | absent |  |  |
| NEO-X20 | Machetero | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X21 | Maldy | Neoperreo |  | confirmed | labelled | 15 | 1 |  | colliding |  | 11 |
| NEO-X22 | NATTI NATASHA | Neoperreo |  | confirmed | labelled | 19 | 12 |  | colliding |  | 13 |
| NEO-X23 | Pieri | Neoperreo |  | candidate | labelled | 7 | 0 |  | coarse |  | 7 |
| NEO-X24 | RASTRI | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X25 | Rattlesnakke | Neoperreo |  | candidate | uncertain | 12 | 0 |  |  |  | 12 |
| NEO-X26 | Santa Muerte | Neoperreo |  | candidate | labelled | 0 | 0 |  | absent |  |  |
| NEO-X27 | Sara Hebe | Neoperreo |  | confirmed | labelled | 14 | 0 |  | coarse |  | 14 |
| NEO-X28 | Standly | Neoperreo |  | confirmed | labelled | 7 | 0 |  | coarse |  | 7 |
| NEO-X29 | Stripclab | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X30 | Sylvia | Neoperreo |  | candidate | uncertain | 0 | 0 |  |  |  |  |
| NEO-X31 | Sückie | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X32 | Tengo Flow | Neoperreo |  | not_found | uncertain | 0 | 0 |  |  |  |  |
| NEO-X33 | York Delhampa | Neoperreo |  | not_found | labelled | 0 | 0 |  | absent |  |  |
| NEO-X34 | Young Miko | Neoperreo |  | confirmed | labelled | 98 | 0 |  | coarse |  | 87 |


### D.9 Dilution of broad labels (MusicBrainz)

| label | case | scene_artists | mb_artists_with_tag | share |
|---|---|---|---|---|
| pop | Neoperreo | 2 | 31119 | 0.000 |
| pop | Asian Underground | 2 | 31119 | 0.000 |
| hip hop | Neoperreo | 3 | 28962 | 0.000 |
| hip hop | Asian Underground | 4 | 28962 | 0.000 |
| hip-hop | Asian Underground | 1 | 28962 | 0.000 |
| electronic | Asian Underground | 8 | 13611 | 0.001 |
| electronic | Neoperreo | 4 | 13611 | 0.000 |
| house | Asian Underground | 1 | 6592 | 0.000 |
| house | Amapiano | 2 | 6592 | 0.000 |
| house | Neoperreo | 2 | 6592 | 0.000 |
| experimental | Asian Underground | 1 | 5918 | 0.000 |
| experimental | Neoperreo | 1 | 5918 | 0.000 |
| dance | Asian Underground | 2 | 5811 | 0.000 |
| dance | Neoperreo | 1 | 5811 | 0.000 |
| ambient | Neoperreo | 1 | 5752 | 0.000 |
| downtempo | Asian Underground | 2 | 5552 | 0.000 |
| soul | Asian Underground | 1 | 4983 | 0.000 |
| techno | Neoperreo | 1 | 4752 | 0.000 |
| techno | Kyiv | 4 | 4752 | 0.001 |
| techno | Asian Underground | 1 | 4752 | 0.000 |
| r&b | Asian Underground | 2 | 4617 | 0.000 |
| r&b | Neoperreo | 1 | 4617 | 0.000 |
| bass | Neoperreo | 1 | 4399 | 0.000 |
| latin | Neoperreo | 3 | 4269 | 0.001 |
| trap | Neoperreo | 2 | 3183 | 0.001 |
| trap | Asian Underground | 1 | 3183 | 0.000 |
| drum and bass | Asian Underground | 3 | 3098 | 0.001 |
| electrónica | Neoperreo | 1 | 3057 | 0.000 |
| electronica | Asian Underground | 1 | 3057 | 0.000 |
| electronica | Neoperreo | 2 | 3057 | 0.001 |
| edm | Asian Underground | 1 | 2645 | 0.000 |
| edm | Neoperreo | 1 | 2645 | 0.000 |
| contemporary r&b | Asian Underground | 1 | 1337 | 0.001 |
| contemporary r&b | Neoperreo | 1 | 1337 | 0.001 |
| reggaeton | Neoperreo | 4 | 1232 | 0.003 |
| dance-pop | Asian Underground | 1 | 1213 | 0.001 |
| dance-pop | Neoperreo | 1 | 1213 | 0.001 |
| world | Asian Underground | 1 | 1099 | 0.001 |
| dub | Asian Underground | 1 | 993 | 0.001 |
| idm | Neoperreo | 1 | 832 | 0.001 |
| idm | Asian Underground | 1 | 832 | 0.001 |
| latin pop | Neoperreo | 1 | 785 | 0.001 |
| trip hop | Asian Underground | 2 | 731 | 0.003 |
| club | Neoperreo | 2 | 644 | 0.003 |
| afrobeats | Amapiano | 2 | 515 | 0.004 |
| afro house | Amapiano | 1 | 372 | 0.003 |
| indian | Asian Underground | 2 | 295 | 0.007 |
| asian | Asian Underground | 1 | 137 | 0.007 |
| trap latino | Neoperreo | 3 | 129 | 0.023 |
| dnb | Asian Underground | 1 | 97 | 0.010 |
| bhangra | Asian Underground | 1 | 70 | 0.014 |
| elektronische musik | Neoperreo | 1 | 2 | 0.500 |


## E. E3: Muzeeglot


### E.1 Validity

| identical_string | top1 | top5 | top10 | n_pairs |
|---|---|---|---|---|
| False | 0.913 | 1 | 1 | 404 |
| True | 0.980 | 1 | 1 | 348 |
| all | 0.944 | 1 | 1 | 752 |


### E.2 Languages of corpus labels (all) vs Muzeeglot coverage

| language | in_muzeeglot | artists_with_label_in_language |
|---|---|---|
| it | False | 122 |
| en | True | 43 |
| und | False | 36 |
| he | False | 27 |
| ja | True | 27 |
| fr | True | 27 |
| es | True | 27 |
| ca | False | 27 |
| pt | False | 26 |
| de | False | 25 |
| tr | False | 25 |
| ru | False | 25 |
| pl | False | 24 |
| sl | False | 24 |
| nl | True | 24 |
| gl | False | 24 |
| cs | True | 24 |
| sv | False | 23 |
| uk | False | 23 |
| fa | False | 22 |
| fi | False | 22 |
| sk | False | 22 |
| az | False | 22 |
| zh | False | 22 |
| zh-hant | False | 22 |
| nb | False | 21 |
| ro | False | 21 |
| eo | False | 21 |
| th | False | 21 |
| eu | False | 21 |
| el | False | 21 |
| ar | False | 21 |
| bg | False | 21 |
| ko | False | 21 |
| be-tarask | False | 20 |
| sr | False | 20 |
| da | False | 20 |
| hy | False | 20 |
| be | False | 19 |
| ga | False | 19 |
| hu | False | 19 |
| id | False | 19 |
| ms | False | 19 |
| cy | False | 18 |
| af | False | 18 |
| lt | False | 18 |
| et | False | 18 |
| lv | False | 18 |
| bs | False | 17 |
| hr | False | 17 |
| la | False | 17 |
| sco | False | 17 |
| vi | False | 17 |
| mzn | False | 16 |
| pt-br | False | 16 |
| oc | False | 16 |
| ka | False | 16 |
| arz | False | 16 |
| mk | False | 16 |
| br | False | 16 |
| bn | False | 15 |
| zh-hans | False | 15 |
| gv | False | 15 |
| sq | False | 14 |
| smn | False | 14 |
| scn | False | 14 |
| nn | False | 14 |
| hi | False | 14 |
| lb | False | 14 |
| en-gb | False | 14 |
| ast | False | 14 |
| ku | False | 14 |
| gsw | False | 14 |
| sh | False | 13 |
| os | False | 13 |
| is | False | 13 |
| io | False | 13 |
| ig | False | 13 |
| an | False | 13 |
| yue | False | 13 |
| se | False | 13 |
| ta | False | 13 |
| sms | False | 13 |
| gd | False | 13 |
| ur | False | 12 |
| pap | False | 12 |
| sr-el | False | 12 |
| nah | False | 12 |
| zh-tw | False | 12 |
| zh-cn | False | 12 |
| sw | False | 12 |
| sr-ec | False | 12 |
| ckb | False | 12 |
| ku-latn | False | 12 |
| pa | False | 12 |
| ba | False | 11 |
| azb | False | 11 |
| kw | False | 11 |
| ml | False | 11 |
| tg | False | 11 |
| te | False | 11 |
| wuu | False | 11 |
| li | False | 11 |
| hyw | False | 11 |
| kk | False | 11 |
| ia | False | 11 |
| dag | False | 11 |
| hif | False | 10 |
| jam | False | 10 |
| as | False | 10 |
| fy | False | 10 |
| ary | False | 10 |
| mt | False | 10 |
| mn | False | 10 |
| bar | False | 10 |
| uz | False | 10 |
| yi | False | 10 |
| my | False | 10 |
| vec | False | 10 |
| pnb | False | 10 |
| gan | False | 9 |
| gcr | False | 9 |
| lmo | False | 9 |
| tt | False | 9 |
| tl | False | 9 |
| yo | False | 9 |
| mwl | False | 9 |
| zh-hk | False | 9 |
| diq | False | 9 |
| fo | False | 9 |
| ang | False | 8 |
| nds | False | 8 |
| udm | False | 8 |
| war | False | 8 |
| xmf | False | 8 |
| szl | False | 8 |
| si | False | 8 |
| sgs | False | 8 |
| sd | False | 8 |
| en-ca | False | 8 |
| nds-nl | False | 8 |
| rue | False | 8 |
| ext | False | 7 |
| tly | False | 7 |
| zh-sg | False | 7 |
| qu | False | 7 |
| tn | False | 7 |
| kn | False | 7 |
| kbp | False | 7 |
| gn | False | 7 |
| jv | False | 6 |
| ky | False | 6 |
| fur | False | 6 |
| cv | False | 6 |
| co | False | 6 |
| ms-arab | False | 6 |
| pcd | False | 6 |
| crh | False | 6 |
| tt-cyrl | False | 6 |
| pap-aw | False | 6 |
| stq | False | 6 |
| tok | False | 6 |
| ab | False | 5 |
| ban | False | 5 |
| zh-my | False | 5 |
| zh-mo | False | 5 |
| zu | False | 5 |
| su | False | 5 |
| wa | False | 5 |
| vro | False | 5 |
| min | False | 5 |
| kl | False | 5 |
| jbo | False | 5 |
| ki | False | 5 |
| am | False | 5 |
| bjn | False | 5 |
| bcl | False | 5 |
| en-us | False | 5 |
| ks | False | 5 |
| rmy | False | 5 |
| sc | False | 5 |
| pag | False | 5 |
| wo | False | 5 |
| tk | False | 5 |
| kaa | False | 4 |
| ilo | False | 4 |
| anp | False | 4 |
| tg-cyrl | False | 4 |
| zea | False | 4 |
| de-ch | False | 4 |
| es-419 | False | 4 |
| iba | False | 4 |
| mr | False | 4 |
| gu | False | 4 |
| hsb | False | 4 |
| ceb | False | 4 |
| bo | False | 4 |
| ne | False | 4 |
| sat | False | 4 |
| pms | False | 3 |
| new | False | 3 |
| nqo | False | 3 |
| myv | False | 3 |
| csb | False | 3 |
| ha | False | 3 |
| skr | False | 3 |
| ht | False | 3 |
| frr | False | 2 |
| bho | False | 2 |
| frc | False | 2 |
| st | False | 2 |
| tw | False | 2 |
| tg-latn | False | 2 |
| ss | False | 2 |
| sjd | False | 2 |
| xh | False | 2 |
| ps | False | 2 |
| sah | False | 2 |
| rsk | False | 2 |
| ln | False | 1 |
| lij | False | 1 |
| lfn | False | 1 |
| kv | False | 1 |
| km | False | 1 |
| fj | False | 1 |
| ce | False | 1 |
| bxr | False | 1 |
| rm | False | 1 |
| sa | False | 1 |
| or | False | 1 |
| pfl | False | 1 |
| olo | False | 1 |
| mi | False | 1 |
| mul | False | 1 |
| nrm | False | 1 |
| mrj | False | 1 |
| mdf | False | 1 |
| mg | False | 1 |
| lzh | False | 1 |
| map-bms | False | 1 |
| simple | False | 1 |
| vep | False | 1 |
| tyv | False | 1 |


### E.3 OOV by source and language

| source | language | n_labels | n_in_vocab | oov_rate |
|---|---|---|---|---|
| deezer_album_genre | it | 540 | 0 | 1 |
| mb_genre | en | 153 | 101 | 0.340 |
| mb_tag | und | 207 | 107 | 0.483 |
| wikidata_genre | en | 69 | 36 | 0.478 |
| wikidata_genre | he | 68 | 0 | 1 |
| wikidata_genre | es | 66 | 30 | 0.545 |
| wikidata_genre | ca | 65 | 0 | 1 |
| wikidata_genre | fr | 65 | 35 | 0.462 |
| wikidata_genre | ja | 65 | 6 | 0.908 |
| wikidata_genre | ru | 61 | 0 | 1 |
| wikidata_genre | pt | 60 | 0 | 1 |
| wikidata_genre | tr | 60 | 0 | 1 |
| wikidata_genre | sl | 58 | 0 | 1 |
| wikidata_genre | gl | 56 | 0 | 1 |
| wikidata_genre | nb | 55 | 0 | 1 |
| wikidata_genre | zh | 55 | 0 | 1 |
| wikidata_genre | de | 54 | 0 | 1 |
| wikidata_genre | it | 53 | 0 | 1 |
| wikidata_genre | ar | 51 | 0 | 1 |
| wikidata_genre | cs | 51 | 30 | 0.412 |
| wikidata_genre | nl | 51 | 31 | 0.392 |
| wikidata_genre | pl | 51 | 0 | 1 |
| wikidata_genre | uk | 51 | 0 | 1 |
| wikidata_genre | zh-hant | 49 | 0 | 1 |
| wikidata_genre | fa | 48 | 0 | 1 |
| wikidata_genre | fi | 48 | 0 | 1 |
| wikidata_genre | sv | 48 | 0 | 1 |
| wikidata_genre | az | 47 | 0 | 1 |
| wikidata_genre | eo | 47 | 0 | 1 |
| wikidata_genre | ko | 47 | 0 | 1 |
| wikidata_genre | da | 45 | 0 | 1 |
| wikidata_genre | el | 44 | 0 | 1 |
| wikidata_genre | bg | 43 | 0 | 1 |
| wikidata_genre | hy | 43 | 0 | 1 |
| wikidata_genre | sk | 43 | 0 | 1 |
| wikidata_genre | sr | 42 | 0 | 1 |
| wikidata_genre | eu | 41 | 0 | 1 |
| wikidata_genre | th | 41 | 0 | 1 |
| wikidata_genre | be | 40 | 0 | 1 |
| wikidata_genre | hu | 40 | 0 | 1 |
| wikidata_genre | ro | 40 | 0 | 1 |
| wikidata_genre | ga | 37 | 0 | 1 |
| wikidata_genre | id | 37 | 0 | 1 |
| wikidata_genre | vi | 37 | 0 | 1 |
| wikidata_genre | be-tarask | 36 | 0 | 1 |
| wikidata_genre | cy | 35 | 0 | 1 |
| wikidata_genre | lt | 35 | 0 | 1 |
| wikidata_genre | lv | 35 | 0 | 1 |
| wikidata_genre | ms | 35 | 0 | 1 |
| wikidata_genre | et | 34 | 0 | 1 |
| wikidata_genre | hr | 34 | 0 | 1 |
| wikidata_genre | sco | 32 | 0 | 1 |
| wikidata_genre | bn | 31 | 0 | 1 |
| wikidata_genre | gv | 31 | 0 | 1 |
| wikidata_genre | mzn | 31 | 0 | 1 |
| wikidata_genre | ast | 30 | 0 | 1 |
| wikidata_genre | nn | 30 | 0 | 1 |
| wikidata_genre | pt-br | 30 | 0 | 1 |
| wikidata_genre | zh-hans | 30 | 0 | 1 |
| wikidata_genre | arz | 29 | 0 | 1 |
| wikidata_genre | bs | 29 | 0 | 1 |
| wikidata_genre | mk | 29 | 0 | 1 |
| wikidata_genre | oc | 28 | 0 | 1 |
| wikidata_genre | ka | 27 | 0 | 1 |
| wikidata_genre | lb | 27 | 0 | 1 |
| wikidata_genre | yue | 26 | 0 | 1 |
| wikidata_genre | af | 25 | 0 | 1 |
| wikidata_genre | gd | 25 | 0 | 1 |
| wikidata_genre | ku | 25 | 0 | 1 |
| wikidata_genre | la | 25 | 0 | 1 |
| wikidata_genre | sh | 25 | 0 | 1 |
| wikidata_genre | br | 24 | 0 | 1 |
| wikidata_genre | en-gb | 23 | 0 | 1 |
| wikidata_genre | hi | 23 | 0 | 1 |
| wikidata_genre | ta | 23 | 0 | 1 |
| wikidata_genre | ur | 23 | 0 | 1 |
| wikidata_genre | zh-tw | 23 | 0 | 1 |
| wikidata_genre | ckb | 22 | 0 | 1 |
| wikidata_genre | is | 22 | 0 | 1 |
| wikidata_genre | se | 22 | 0 | 1 |
| wikidata_genre | os | 21 | 0 | 1 |
| wikidata_genre | scn | 21 | 0 | 1 |
| wikidata_genre | sms | 21 | 0 | 1 |
| wikidata_genre | te | 21 | 0 | 1 |
| wikidata_genre | tg | 21 | 0 | 1 |
| wikidata_genre | hyw | 20 | 0 | 1 |
| wikidata_genre | ig | 20 | 0 | 1 |
| wikidata_genre | smn | 20 | 0 | 1 |
| wikidata_genre | sq | 20 | 0 | 1 |
| wikidata_genre | zh-cn | 20 | 0 | 1 |
| wikidata_genre | ba | 19 | 0 | 1 |
| wikidata_genre | ext | 19 | 0 | 1 |
| wikidata_genre | kk | 19 | 0 | 1 |
| wikidata_genre | mt | 19 | 0 | 1 |
| wikidata_genre | pa | 19 | 0 | 1 |
| wikidata_genre | uz | 19 | 0 | 1 |
| wikidata_genre | dag | 18 | 0 | 1 |
| wikidata_genre | gsw | 18 | 0 | 1 |
| wikidata_genre | ku-latn | 18 | 0 | 1 |
| wikidata_genre | ml | 18 | 0 | 1 |
| wikidata_genre | sw | 18 | 0 | 1 |
| wikidata_genre | an | 17 | 0 | 1 |
| wikidata_genre | zh-hk | 17 | 0 | 1 |
| wikidata_genre | ary | 16 | 0 | 1 |
| wikidata_genre | nah | 16 | 0 | 1 |
| wikidata_genre | sr-ec | 16 | 0 | 1 |
| wikidata_genre | sr-el | 16 | 0 | 1 |
| wikidata_genre | vec | 16 | 0 | 1 |
| wikidata_genre | azb | 15 | 0 | 1 |
| wikidata_genre | en-ca | 15 | 0 | 1 |
| wikidata_genre | ia | 15 | 0 | 1 |
| wikidata_genre | io | 15 | 0 | 1 |
| wikidata_genre | kw | 15 | 0 | 1 |
| wikidata_genre | my | 15 | 0 | 1 |
| wikidata_genre | pap | 15 | 0 | 1 |
| wikidata_genre | wuu | 15 | 0 | 1 |
| wikidata_genre | li | 14 | 0 | 1 |
| wikidata_genre | mn | 14 | 0 | 1 |
| wikidata_genre | as | 13 | 0 | 1 |
| wikidata_genre | fo | 13 | 0 | 1 |
| wikidata_genre | hif | 13 | 0 | 1 |
| wikidata_genre | pnb | 13 | 0 | 1 |
| wikidata_genre | tt | 13 | 0 | 1 |
| wikidata_genre | yi | 13 | 0 | 1 |
| wikidata_genre | bar | 12 | 0 | 1 |
| wikidata_genre | co | 12 | 0 | 1 |
| wikidata_genre | diq | 12 | 0 | 1 |
| wikidata_genre | fy | 12 | 0 | 1 |
| wikidata_genre | jam | 12 | 0 | 1 |
| wikidata_genre | tl | 12 | 0 | 1 |
| wikidata_genre | zh-sg | 12 | 0 | 1 |
| wikidata_genre | gan | 11 | 0 | 1 |
| wikidata_genre | gcr | 11 | 0 | 1 |
| wikidata_genre | mwl | 11 | 0 | 1 |
| wikidata_genre | yo | 11 | 0 | 1 |
| wikidata_genre | en-us | 10 | 0 | 1 |
| wikidata_genre | lmo | 10 | 0 | 1 |
| wikidata_genre | ms-arab | 10 | 0 | 1 |
| wikidata_genre | sd | 10 | 0 | 1 |
| wikidata_genre | szl | 10 | 0 | 1 |
| wikidata_genre | xmf | 10 | 0 | 1 |
| wikidata_genre | fur | 9 | 0 | 1 |
| wikidata_genre | kn | 9 | 0 | 1 |
| wikidata_genre | ks | 9 | 0 | 1 |
| wikidata_genre | nds | 9 | 0 | 1 |
| wikidata_genre | nds-nl | 9 | 0 | 1 |
| wikidata_genre | rue | 9 | 0 | 1 |
| wikidata_genre | sgs | 9 | 0 | 1 |
| wikidata_genre | si | 9 | 0 | 1 |
| wikidata_genre | udm | 9 | 0 | 1 |
| wikidata_genre | war | 9 | 0 | 1 |
| wikidata_genre | ang | 8 | 0 | 1 |
| wikidata_genre | es-419 | 8 | 0 | 1 |
| wikidata_genre | ky | 8 | 0 | 1 |
| wikidata_genre | qu | 8 | 0 | 1 |
| wikidata_genre | stq | 8 | 0 | 1 |
| wikidata_genre | crh | 7 | 0 | 1 |
| wikidata_genre | gn | 7 | 0 | 1 |
| wikidata_genre | gu | 7 | 0 | 1 |
| wikidata_genre | kbp | 7 | 0 | 1 |
| wikidata_genre | mr | 7 | 0 | 1 |
| wikidata_genre | ne | 7 | 0 | 1 |
| wikidata_genre | pcd | 7 | 0 | 1 |
| wikidata_genre | sc | 7 | 0 | 1 |
| wikidata_genre | tly | 7 | 0 | 1 |
| wikidata_genre | tn | 7 | 0 | 1 |
| wikidata_genre | bo | 6 | 0 | 1 |
| wikidata_genre | cv | 6 | 0 | 1 |
| wikidata_genre | de-ch | 6 | 0 | 1 |
| wikidata_genre | jv | 6 | 0 | 1 |
| wikidata_genre | kl | 6 | 0 | 1 |
| wikidata_genre | pap-aw | 6 | 0 | 1 |
| wikidata_genre | su | 6 | 0 | 1 |
| wikidata_genre | tg-cyrl | 6 | 0 | 1 |
| wikidata_genre | tk | 6 | 0 | 1 |
| wikidata_genre | tok | 6 | 0 | 1 |
| wikidata_genre | tt-cyrl | 6 | 0 | 1 |
| wikidata_genre | vro | 6 | 0 | 1 |
| wikidata_genre | zh-my | 6 | 0 | 1 |
| wikidata_genre | zu | 6 | 0 | 1 |
| wikidata_genre | ab | 5 | 0 | 1 |
| wikidata_genre | am | 5 | 0 | 1 |
| wikidata_genre | anp | 5 | 0 | 1 |
| wikidata_genre | ban | 5 | 0 | 1 |
| wikidata_genre | bcl | 5 | 0 | 1 |
| wikidata_genre | bjn | 5 | 0 | 1 |
| wikidata_genre | ceb | 5 | 0 | 1 |
| wikidata_genre | jbo | 5 | 0 | 1 |
| wikidata_genre | ki | 5 | 0 | 1 |
| wikidata_genre | min | 5 | 0 | 1 |
| wikidata_genre | pag | 5 | 0 | 1 |
| wikidata_genre | rmy | 5 | 0 | 1 |
| wikidata_genre | sat | 5 | 0 | 1 |
| wikidata_genre | wa | 5 | 0 | 1 |
| wikidata_genre | wo | 5 | 0 | 1 |
| wikidata_genre | zh-mo | 5 | 0 | 1 |
| wikidata_genre | hsb | 4 | 0 | 1 |
| wikidata_genre | ht | 4 | 0 | 1 |
| wikidata_genre | iba | 4 | 0 | 1 |
| wikidata_genre | ilo | 4 | 0 | 1 |
| wikidata_genre | kaa | 4 | 0 | 1 |
| wikidata_genre | new | 4 | 0 | 1 |
| wikidata_genre | pms | 4 | 0 | 1 |
| wikidata_genre | zea | 4 | 0 | 1 |
| wikidata_genre | bho | 3 | 0 | 1 |
| wikidata_genre | csb | 3 | 0 | 1 |
| wikidata_genre | ha | 3 | 0 | 1 |
| wikidata_genre | myv | 3 | 0 | 1 |
| wikidata_genre | nqo | 3 | 0 | 1 |
| wikidata_genre | sa | 3 | 0 | 1 |
| wikidata_genre | sjd | 3 | 0 | 1 |
| wikidata_genre | skr | 3 | 0 | 1 |
| wikidata_genre | frc | 2 | 0 | 1 |
| wikidata_genre | frr | 2 | 0 | 1 |
| wikidata_genre | ps | 2 | 0 | 1 |
| wikidata_genre | rsk | 2 | 0 | 1 |
| wikidata_genre | sah | 2 | 0 | 1 |
| wikidata_genre | ss | 2 | 0 | 1 |
| wikidata_genre | st | 2 | 0 | 1 |
| wikidata_genre | tg-latn | 2 | 0 | 1 |
| wikidata_genre | tw | 2 | 0 | 1 |
| wikidata_genre | xh | 2 | 0 | 1 |
| wikidata_genre | bxr | 1 | 0 | 1 |
| wikidata_genre | ce | 1 | 0 | 1 |
| wikidata_genre | fj | 1 | 0 | 1 |
| wikidata_genre | km | 1 | 0 | 1 |
| wikidata_genre | kv | 1 | 0 | 1 |
| wikidata_genre | lfn | 1 | 0 | 1 |
| wikidata_genre | lij | 1 | 0 | 1 |
| wikidata_genre | ln | 1 | 0 | 1 |
| wikidata_genre | lzh | 1 | 0 | 1 |
| wikidata_genre | map-bms | 1 | 0 | 1 |
| wikidata_genre | mdf | 1 | 0 | 1 |
| wikidata_genre | mg | 1 | 0 | 1 |
| wikidata_genre | mi | 1 | 0 | 1 |
| wikidata_genre | mrj | 1 | 0 | 1 |
| wikidata_genre | mul | 1 | 0 | 1 |
| wikidata_genre | nrm | 1 | 0 | 1 |
| wikidata_genre | olo | 1 | 0 | 1 |
| wikidata_genre | or | 1 | 0 | 1 |
| wikidata_genre | pfl | 1 | 0 | 1 |
| wikidata_genre | rm | 1 | 0 | 1 |
| wikidata_genre | simple | 1 | 0 | 1 |
| wikidata_genre | tyv | 1 | 0 | 1 |
| wikidata_genre | vep | 1 | 0 | 1 |


### E.4 Artists whose labels are all OOV

| case | n_artists_with_labels | n_all_oov | share_all_oov |
|---|---|---|---|
| Amapiano | 51 | 48 | 0.941 |
| Asian Underground | 22 | 5 | 0.227 |
| Kyiv | 14 | 10 | 0.714 |
| Mahraganat | 8 | 8 | 1 |
| Neoperreo | 28 | 17 | 0.607 |


### E.5 In-vocabulary source labels used (gold-A)

| vocab_key | artists | cases |
|---|---|---|
| en:electronic music | 13 | Asian Underground, Neoperreo |
| en:hip hop | 7 | Asian Underground, Neoperreo |
| en:reggaeton | 7 | Neoperreo |
| en:techno | 6 | Asian Underground, Kyiv, Neoperreo |
| en:house music | 5 | Amapiano, Asian Underground, Neoperreo |
| en:electronica | 5 | Asian Underground, Neoperreo |
| nl:hiphop | 5 | Asian Underground, Neoperreo |
| cs:hip hop | 5 | Asian Underground, Neoperreo |
| cs:pop music | 4 | Asian Underground |
| es:pop | 4 | Asian Underground |
| fr:reggaeton | 4 | Neoperreo |
| nl:popmuziek | 4 | Asian Underground |
| en:world music | 4 | Asian Underground |
| en:electropop | 4 | Asian Underground, Neoperreo |
| fr:pop | 4 | Asian Underground |
| es:reguetón | 4 | Neoperreo |
| en:dance music | 4 | Asian Underground, Neoperreo |
| en:pop music | 4 | Asian Underground |
| en:pop | 4 | Asian Underground, Neoperreo |
| en:trap music | 4 | Asian Underground, Neoperreo |
| en:r&b | 3 | Asian Underground, Neoperreo |
| en:drum and bass | 3 | Asian Underground |
| nl:wereldmuziek | 3 | Asian Underground |
| fr:musique du monde | 3 | Asian Underground |
| cs:electronica | 3 | Asian Underground |
| es:electrónica | 3 | Asian Underground |
| fr:electronica | 3 | Asian Underground |
| en:pop rap | 3 | Asian Underground, Neoperreo |
| en:latin music | 3 | Neoperreo |
| en:trip hop | 3 | Asian Underground |
| cs:world music | 3 | Asian Underground |
| en:dancehall | 3 | Asian Underground, Neoperreo |
| ja:エレクトロニカ | 3 | Asian Underground |
| en:experimental music | 3 | Asian Underground, Neoperreo |
| es:música electrónica | 2 | Asian Underground |
| es:pop rap | 2 | Asian Underground, Neoperreo |
| es:música experimental | 2 | Asian Underground, Neoperreo |
| fr:musique électronique | 2 | Asian Underground |
| cs:experimentální hudba | 2 | Asian Underground, Neoperreo |
| cs:elektronická hudba | 2 | Asian Underground |
| fr:musique expérimentale | 2 | Asian Underground, Neoperreo |
| en:grime music | 2 | Asian Underground, Neoperreo |
| en:contemporary r&b | 2 | Asian Underground, Neoperreo |
| cs:taneční hudba | 2 | Asian Underground |
| nl:elektronische muziek | 2 | Asian Underground |
| fr:musique de danse | 2 | Asian Underground |
| en:latin pop | 2 | Neoperreo |
| en:world fusion | 2 | Asian Underground |
| en:soundtrack | 2 | Asian Underground |
| en:downtempo | 2 | Asian Underground |
| nl:dancemuziek | 2 | Asian Underground |
| fr:pop rap | 2 | Asian Underground, Neoperreo |
| nl:experimentele muziek | 2 | Asian Underground, Neoperreo |
| cs:alternativní rock | 1 | Asian Underground |
| cs:klasická hudba | 1 | Asian Underground |
| cs:jazz | 1 | Asian Underground |
| cs:house music | 1 | Amapiano |
| cs:latin pop | 1 | Neoperreo |
| en:film score | 1 | Asian Underground |
| en:electronic dance music | 1 | Asian Underground |
| en:electro | 1 | Asian Underground |
| en:dark wave | 1 | Neoperreo |
| en:cumbia | 1 | Neoperreo |
| cs:trip hop | 1 | Asian Underground |
| en:alternative dance | 1 | Asian Underground |
| en:alternative hip hop | 1 | Asian Underground |
| en:alternative pop | 1 | Neoperreo |
| en:alternative r&b | 1 | Neoperreo |
| en:dub music | 1 | Asian Underground |
| en:contemporary christian music | 1 | Asian Underground |
| cs:techno | 1 | Asian Underground |
| cs:soft rock | 1 | Asian Underground |
| cs:pop rock | 1 | Asian Underground |
| en:tropical music | 1 | Neoperreo |
| en:underground hip hop | 1 | Neoperreo |
| en:ragga | 1 | Asian Underground |
| en:raga rock | 1 | Asian Underground |
| en:rave music | 1 | Asian Underground |
| en:reggae | 1 | Asian Underground |
| en:soft rock | 1 | Asian Underground |
| en:soul music | 1 | Asian Underground |
| en:new rave | 1 | Asian Underground |
| en:jazz | 1 | Asian Underground |
| en:indietronica | 1 | Asian Underground |
| en:political hip hop | 1 | Asian Underground |
| en:nu jazz | 1 | Asian Underground |
| en:pop rock | 1 | Asian Underground |
| en:popular music | 1 | Neoperreo |
| en:psychedelic music | 1 | Asian Underground |
| en:industrial music | 1 | Neoperreo |
| en:classical music | 1 | Asian Underground |
| en:ambient music | 1 | Neoperreo |
| en:ambient house | 1 | Asian Underground |
| en:alternative rock | 1 | Asian Underground |
| es:pop latino | 1 | Neoperreo |
| es:trap | 1 | Neoperreo |
| es:electropop | 1 | Neoperreo |
| es:rock alternativo | 1 | Asian Underground |
| es:rap alternativo | 1 | Asian Underground |
| es:r&b contemporáneo | 1 | Asian Underground |
| es:pop rock | 1 | Asian Underground |
| es:música house | 1 | Amapiano |
| es:música clásica | 1 | Asian Underground |
| es:jazz | 1 | Asian Underground |
| en:worldbeat | 1 | Asian Underground |
| fr:pop latino | 1 | Neoperreo |
| fr:musique bretonne | 1 | Amapiano |
| fr:musique classique | 1 | Asian Underground |
| es:techno | 1 | Asian Underground |
| es:trip hop | 1 | Asian Underground |
| fr:electropop | 1 | Neoperreo |
| fr:house | 1 | Amapiano |
| fr:jazz | 1 | Asian Underground |
| es:soft rock | 1 | Asian Underground |
| fr:trip hop | 1 | Asian Underground |
| fr:techno | 1 | Asian Underground |
| fr:pop rock | 1 | Asian Underground |
| fr:rnb contemporain | 1 | Asian Underground |
| fr:rock alternatif | 1 | Asian Underground |
| fr:soft rock | 1 | Asian Underground |
| fr:ragga | 1 | Asian Underground |
| nl:dance | 1 | Asian Underground |
| nl:alternatieve rock | 1 | Asian Underground |
| nl:alternatieve hiphop | 1 | Asian Underground |
| ja:テクノ | 1 | Asian Underground |
| ja:ジャズ | 1 | Asian Underground |
| ja:エレクトロポップ | 1 | Neoperreo |
| nl:electropop | 1 | Neoperreo |
| nl:jazz | 1 | Asian Underground |
| nl:latin pop | 1 | Neoperreo |
| nl:klassieke muziek | 1 | Asian Underground |
| nl:poprock | 1 | Asian Underground |
| nl:moderne r&b | 1 | Asian Underground |
| nl:softrock | 1 | Asian Underground |
| nl:techno | 1 | Asian Underground |
| nl:trap | 1 | Neoperreo |
| nl:triphop | 1 | Asian Underground |


### E.6 hit@k, all denominators

| case | denominator | gold | k | n | hits | hit_at_k |
|---|---|---|---|---|---|---|
| Amapiano | artists_with_in_vocab_labels | any | 1 | 3 | 1 | 0.333 |
| Amapiano | artists_with_in_vocab_labels | any | 5 | 3 | 1 | 0.333 |
| Amapiano | artists_with_in_vocab_labels | any | 10 | 3 | 1 | 0.333 |
| Amapiano | artists_with_in_vocab_labels | relevant | 1 | 3 | 0 | 0 |
| Amapiano | artists_with_in_vocab_labels | relevant | 5 | 3 | 0 | 0 |
| Amapiano | artists_with_in_vocab_labels | relevant | 10 | 3 | 0 | 0 |
| Amapiano | all_labelled_artists | any | 1 | 68 | 1 | 0.015 |
| Amapiano | all_labelled_artists | any | 5 | 68 | 1 | 0.015 |
| Amapiano | all_labelled_artists | any | 10 | 68 | 1 | 0.015 |
| Amapiano | all_labelled_artists | relevant | 1 | 68 | 0 | 0 |
| Amapiano | all_labelled_artists | relevant | 5 | 68 | 0 | 0 |
| Amapiano | all_labelled_artists | relevant | 10 | 68 | 0 | 0 |
| Neoperreo | artists_with_in_vocab_labels | any | 1 | 11 | 8 | 0.727 |
| Neoperreo | artists_with_in_vocab_labels | any | 5 | 11 | 8 | 0.727 |
| Neoperreo | artists_with_in_vocab_labels | any | 10 | 11 | 9 | 0.818 |
| Neoperreo | artists_with_in_vocab_labels | relevant | 1 | 11 | 1 | 0.091 |
| Neoperreo | artists_with_in_vocab_labels | relevant | 5 | 11 | 1 | 0.091 |
| Neoperreo | artists_with_in_vocab_labels | relevant | 10 | 11 | 2 | 0.182 |
| Neoperreo | all_labelled_artists | any | 1 | 36 | 8 | 0.222 |
| Neoperreo | all_labelled_artists | any | 5 | 36 | 8 | 0.222 |
| Neoperreo | all_labelled_artists | any | 10 | 36 | 9 | 0.250 |
| Neoperreo | all_labelled_artists | relevant | 1 | 36 | 1 | 0.028 |
| Neoperreo | all_labelled_artists | relevant | 5 | 36 | 1 | 0.028 |
| Neoperreo | all_labelled_artists | relevant | 10 | 36 | 2 | 0.056 |
| Kyiv | artists_with_in_vocab_labels | any | 1 | 3 | 3 | 1 |
| Kyiv | artists_with_in_vocab_labels | any | 5 | 3 | 3 | 1 |
| Kyiv | artists_with_in_vocab_labels | any | 10 | 3 | 3 | 1 |
| Kyiv | artists_with_in_vocab_labels | relevant | 1 | 3 | 0 | 0 |
| Kyiv | artists_with_in_vocab_labels | relevant | 5 | 3 | 1 | 0.333 |
| Kyiv | artists_with_in_vocab_labels | relevant | 10 | 3 | 2 | 0.667 |
| Kyiv | all_labelled_artists | any | 1 | 15 | 3 | 0.200 |
| Kyiv | all_labelled_artists | any | 5 | 15 | 3 | 0.200 |
| Kyiv | all_labelled_artists | any | 10 | 15 | 3 | 0.200 |
| Kyiv | all_labelled_artists | relevant | 1 | 15 | 0 | 0 |
| Kyiv | all_labelled_artists | relevant | 5 | 15 | 1 | 0.067 |
| Kyiv | all_labelled_artists | relevant | 10 | 15 | 2 | 0.133 |
| Asian Underground | artists_with_in_vocab_labels | any | 1 | 16 | 6 | 0.375 |
| Asian Underground | artists_with_in_vocab_labels | any | 5 | 16 | 7 | 0.438 |
| Asian Underground | artists_with_in_vocab_labels | any | 10 | 16 | 8 | 0.500 |
| Asian Underground | artists_with_in_vocab_labels | relevant | 1 | 16 | 1 | 0.062 |
| Asian Underground | artists_with_in_vocab_labels | relevant | 5 | 16 | 1 | 0.062 |
| Asian Underground | artists_with_in_vocab_labels | relevant | 10 | 16 | 1 | 0.062 |
| Asian Underground | all_labelled_artists | any | 1 | 26 | 6 | 0.231 |
| Asian Underground | all_labelled_artists | any | 5 | 26 | 7 | 0.269 |
| Asian Underground | all_labelled_artists | any | 10 | 26 | 8 | 0.308 |
| Asian Underground | all_labelled_artists | relevant | 1 | 26 | 1 | 0.038 |
| Asian Underground | all_labelled_artists | relevant | 5 | 26 | 1 | 0.038 |
| Asian Underground | all_labelled_artists | relevant | 10 | 26 | 1 | 0.038 |
| Mahraganat | artists_with_in_vocab_labels | any | 1 | 0 | 0 |  |
| Mahraganat | artists_with_in_vocab_labels | any | 5 | 0 | 0 |  |
| Mahraganat | artists_with_in_vocab_labels | any | 10 | 0 | 0 |  |
| Mahraganat | artists_with_in_vocab_labels | relevant | 1 | 0 | 0 |  |
| Mahraganat | artists_with_in_vocab_labels | relevant | 5 | 0 | 0 |  |
| Mahraganat | artists_with_in_vocab_labels | relevant | 10 | 0 | 0 |  |
| Mahraganat | all_labelled_artists | any | 1 | 18 | 0 | 0 |
| Mahraganat | all_labelled_artists | any | 5 | 18 | 0 | 0 |
| Mahraganat | all_labelled_artists | any | 10 | 18 | 0 | 0 |
| Mahraganat | all_labelled_artists | relevant | 1 | 18 | 0 | 0 |
| Mahraganat | all_labelled_artists | relevant | 5 | 18 | 0 | 0 |
| Mahraganat | all_labelled_artists | relevant | 10 | 18 | 0 | 0 |


### E.7 Per-artist hits (gold-A, labelled)

| artist_id | name | case | n_in_vocab | n_gold | n_gold_relevant | hit1_any | hit5_any | hit10_any | hit1_relevant | hit5_relevant | hit10_relevant |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KYI-013 | Incorrect Waves | Kyiv | 0 | 1 | 0 |  |  |  |  |  |  |
| KYI-024 | Omon Breaker | Kyiv | 0 | 3 | 2 |  |  |  |  |  |  |
| KYI-012 | Hanna Svirska | Kyiv | 0 | 1 | 0 |  |  |  |  |  |  |
| KYI-017 | Koloah | Kyiv | 0 | 5 | 4 |  |  |  |  |  |  |
| KYI-022 | Nastya Vogan | Kyiv | 1 | 2 | 1 | Y | Y | Y |  |  | Y |
| KYI-031 | Tofudj | Kyiv | 0 | 3 | 0 |  |  |  |  |  |  |
| KYI-033 | Voin Oruwu | Kyiv | 0 | 3 | 1 |  |  |  |  |  |  |
| KYI-028 | Recid | Kyiv | 1 | 1 | 0 | Y | Y | Y |  |  |  |
| KYI-014 | John Object | Kyiv | 0 | 1 | 0 |  |  |  |  |  |  |
| KYI-009 | DJ Tool | Kyiv | 1 | 6 | 3 | Y | Y | Y |  | Y | Y |
| KYI-011 | Gael | Kyiv | 0 | 4 | 2 |  |  |  |  |  |  |
| KYI-018 | Lectromagnetique | Kyiv | 0 | 5 | 3 |  |  |  |  |  |  |
| KYI-007 | Demian Feriy | Kyiv | 0 | 2 | 0 |  |  |  |  |  |  |
| KYI-032 | Ujif Notfound | Kyiv | 0 | 4 | 2 |  |  |  |  |  |  |
| KYI-023 | Oleksii Podat | Kyiv | 0 | 4 | 3 |  |  |  |  |  |  |
| AMA-015 | DJ Maphorisa | Amapiano | 4 | 5 | 3 | Y | Y | Y |  |  |  |
| AMA-024 | Kabza De Small | Amapiano | 0 | 3 | 2 |  |  |  |  |  |  |
| AMA-013 | De Mthuda | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-030 | Kwiish SA | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-049 | Samthing Soweto | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-054 | Sha Sha | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-037 | MFR Souls | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-052 | Semi Tee | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-020 | Focalistic | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-006 | Busta 929 | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-019 | Felo Le Tee | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-067 | Young Stunna | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-008 | Ch'cco | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-033 | Mas Musiq | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-016 | DJ Stokie | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-018 | Dlala Thukzin | Amapiano | 1 | 3 | 3 |  |  |  |  |  |  |
| AMA-065 | Uncle Waffles | Amapiano | 0 | 2 | 2 |  |  |  |  |  |  |
| AMA-064 | uLazi | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-031 | Lady Amar | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-063 | Tyler ICU | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-040 | Murumba Pitch | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-045 | Pabi Cooper | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-003 | Aymos | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-001 | 2Point1 | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-002 | 2wobunnies | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-005 | Bassie | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-012 | DBN Gogo | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-056 | Shaunmusiq | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-041 | Myztro | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-057 | Sho Madjozi | Amapiano | 0 | 4 | 2 |  |  |  |  |  |  |
| AMA-011 | Daliwonga | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-046 | Pcee | Amapiano | 0 | 3 | 1 |  |  |  |  |  |  |
| AMA-053 | Sfarzo Rtee | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-036 | Mellow | Amapiano | 0 | 3 | 3 |  |  |  |  |  |  |
| AMA-035 | Megadrumz | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-061 | TitoM | Amapiano | 1 | 1 | 1 |  |  |  |  |  |  |
| AMA-017 | DJ Tshegu | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-007 | Ceeka RSA | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-022 | HarryCane | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-055 | Shakes | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-025 | Kamo Mphela | Amapiano | 0 | 4 | 3 |  |  |  |  |  |  |
| AMA-048 | Sam Deep | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-026 | Kelvin Momo | Amapiano | 0 | 2 | 2 |  |  |  |  |  |  |
| AMA-034 | MaWhoo | Amapiano | 0 | 2 | 2 |  |  |  |  |  |  |
| AMA-032 | Major League DJz | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-023 | Juls | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-038 | Mr JazziQ | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-044 | Oskido | Amapiano | 0 | 4 | 1 |  |  |  |  |  |  |
| AMA-050 | Scorpion Kings | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-028 | King Monada | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-058 | Soweto's Finest | Amapiano | 0 | 2 | 2 |  |  |  |  |  |  |
| AMA-021 | Gaba Cannal | Amapiano | 0 | 4 | 2 |  |  |  |  |  |  |
| AMA-014 | DJ Jaivane | Amapiano | 0 | 2 | 2 |  |  |  |  |  |  |
| AMA-029 | KMAT | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-068 | Zee Nxumalo | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-004 | Babalwa M | Amapiano | 0 | 3 | 3 |  |  |  |  |  |  |
| AMA-059 | Stixx | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-043 | Oscar Mbo | Amapiano | 0 | 6 | 4 |  |  |  |  |  |  |
| AMA-062 | TNK MusiQ | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-047 | Royal Musiq | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-051 | Scotts Maphuma | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-066 | Vigro Deep | Amapiano | 0 | 3 | 1 |  |  |  |  |  |  |
| AMA-027 | Khalil Harrison | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-039 | Mr Pilato | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-010 | Cyfred | Amapiano | 0 | 2 | 2 |  |  |  |  |  |  |
| AMA-009 | Costa Titch | Amapiano | 0 | 2 | 1 |  |  |  |  |  |  |
| AMA-042 | Ntate Stunna | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| AMA-060 | TeepeeMassoxs | Amapiano | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-003 | Bellakath | Neoperreo | 3 | 2 | 1 | Y | Y | Y |  |  |  |
| NEO-023 | Ms Nina | Neoperreo | 1 | 5 | 3 | Y | Y | Y |  |  | Y |
| NEO-011 | Isabella Lovestory | Neoperreo | 16 | 4 | 2 | Y | Y | Y |  |  |  |
| NEO-034 | Tomasa del Real | Neoperreo | 4 | 2 | 1 | Y | Y | Y |  |  |  |
| NEO-005 | cherry chola | Neoperreo | 0 | 2 | 1 |  |  |  |  |  |  |
| NEO-026 | Rosa Pistola | Neoperreo | 3 | 1 | 1 |  |  |  |  |  |  |
| NEO-004 | Charly Gynn | Neoperreo | 0 | 4 | 3 |  |  |  |  |  |  |
| NEO-020 | lila sky | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-006 | Chico Sonido | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-029 | Six Sex | Neoperreo | 2 | 5 | 3 |  |  | Y |  |  |  |
| NEO-021 | Lizz | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-031 | Taichu | Neoperreo | 9 | 2 | 1 | Y | Y | Y |  |  |  |
| NEO-017 | La Favi | Neoperreo | 9 | 5 | 3 | Y | Y | Y |  |  |  |
| NEO-024 | Paul Marmota | Neoperreo | 0 | 3 | 1 |  |  |  |  |  |  |
| NEO-032 | Talisto | Neoperreo | 0 | 3 | 2 |  |  |  |  |  |  |
| NEO-027 | Sasha Sathya | Neoperreo | 0 | 5 | 3 |  |  |  |  |  |  |
| NEO-016 | King Doudou | Neoperreo | 0 | 6 | 5 |  |  |  |  |  |  |
| NEO-010 | Florentino | Neoperreo | 0 | 5 | 3 |  |  |  |  |  |  |
| NEO-012 | Jace Kimura | Neoperreo | 0 | 2 | 1 |  |  |  |  |  |  |
| NEO-018 | La Goony Chonga | Neoperreo | 8 | 4 | 1 | Y | Y | Y |  |  |  |
| NEO-002 | Bad Gyal | Neoperreo | 4 | 1 | 1 |  |  |  |  |  |  |
| NEO-001 | Arca | Neoperreo | 16 | 6 | 4 | Y | Y | Y | Y | Y | Y |
| NEO-028 | Sassyggirl | Neoperreo | 0 | 2 | 1 |  |  |  |  |  |  |
| NEO-014 | Kelman Duran | Neoperreo | 0 | 2 | 2 |  |  |  |  |  |  |
| NEO-033 | TECH GRL | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-035 | Ynfynyt Scroll | Neoperreo | 0 | 6 | 3 |  |  |  |  |  |  |
| NEO-009 | El Plvybxy | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-013 | Jamez Manuel | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-008 | DJ Sustancia | Neoperreo | 0 | 1 | 1 |  |  |  |  |  |  |
| NEO-019 | La Zowi | Neoperreo | 0 | 4 | 2 |  |  |  |  |  |  |
| NEO-036 | Yung Beef | Neoperreo | 0 | 4 | 1 |  |  |  |  |  |  |
| NEO-015 | Khaled | Neoperreo | 0 | 3 | 0 |  |  |  |  |  |  |
| NEO-030 | Somadamantina | Neoperreo | 0 | 2 | 1 |  |  |  |  |  |  |
| NEO-022 | MC Buzz | Neoperreo | 0 | 3 | 1 |  |  |  |  |  |  |
| NEO-007 | Dinamarca | Neoperreo | 0 | 4 | 3 |  |  |  |  |  |  |
| NEO-025 | Rosa Perreo | Neoperreo | 0 | 6 | 2 |  |  |  |  |  |  |
| MAH-014 | Oka W Ortega | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-007 | El Madfaagya | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-013 | Oka | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-009 | Filo | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-004 | DJ Figo | Mahraganat | 0 | 2 | 1 |  |  |  |  |  |  |
| MAH-018 | Sadat | Mahraganat | 0 | 2 | 1 |  |  |  |  |  |  |
| MAH-017 | Rozzma | Mahraganat | 0 | 4 | 3 |  |  |  |  |  |  |
| MAH-002 | Abyusif | Mahraganat | 0 | 3 | 1 |  |  |  |  |  |  |
| MAH-006 | El Dakhlaweya | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-003 | Amr Haha | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-019 | Wegz | Mahraganat | 0 | 5 | 3 |  |  |  |  |  |  |
| MAH-008 | El Sawareekh | Mahraganat | 0 | 2 | 1 |  |  |  |  |  |  |
| MAH-016 | Ortega | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-015 | Omar Kamal | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-011 | Hassan Shakosh | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-010 | Hamo Bika | Mahraganat | 0 | 1 | 1 |  |  |  |  |  |  |
| MAH-001 | 3enba | Mahraganat | 0 | 2 | 1 |  |  |  |  |  |  |
| MAH-012 | Mohamed Ramadan | Mahraganat | 0 | 3 | 2 |  |  |  |  |  |  |
| ASI-028 | Talvin Singh | Asian Underground | 0 | 5 | 2 |  |  |  |  |  |  |
| ASI-026 | State of Bengal | Asian Underground | 2 | 4 | 2 |  |  |  |  |  |  |
| ASI-002 | A. R. Rahman | Asian Underground | 43 | 4 | 2 | Y | Y | Y | Y | Y | Y |
| ASI-003 | Amar | Asian Underground | 2 | 3 | 2 |  |  |  |  |  |  |
| ASI-018 | Kingsuk Biswas | Asian Underground | 0 | 4 | 1 |  |  |  |  |  |  |
| ASI-021 | Nitin Sawhney | Asian Underground | 13 | 6 | 2 | Y | Y | Y |  |  |  |
| ASI-006 | Asian Dub Foundation | Asian Underground | 7 | 4 | 2 | Y | Y | Y |  |  |  |
| ASI-004 | Ananda Shankar | Asian Underground | 6 | 1 | 1 |  |  |  |  |  |  |
| ASI-009 | Black Star Liner | Asian Underground | 12 | 3 | 1 | Y | Y | Y |  |  |  |
| ASI-016 | Joi | Asian Underground | 1 | 4 | 1 |  |  | Y |  |  |  |
| ASI-013 | Fun-Da-Mental | Asian Underground | 6 | 6 | 4 | Y | Y | Y |  |  |  |
| ASI-030 | Uzma | Asian Underground | 0 | 1 | 1 |  |  |  |  |  |  |
| ASI-029 | TJ Rehmi | Asian Underground | 1 | 1 | 1 |  |  |  |  |  |  |
| ASI-020 | Mo Magic | Asian Underground | 0 | 1 | 1 |  |  |  |  |  |  |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | 0 | 1 | 1 |  |  |  |  |  |  |
| ASI-027 | Swami | Asian Underground | 6 | 4 | 1 |  |  |  |  |  |  |
| ASI-023 | Panjabi MC | Asian Underground | 7 | 3 | 2 |  |  |  |  |  |  |
| ASI-005 | Apache Indian | Asian Underground | 2 | 1 | 1 |  |  |  |  |  |  |
| ASI-015 | Jay Sean | Asian Underground | 17 | 5 | 2 | Y | Y | Y |  |  |  |
| ASI-019 | M.I.A. | Asian Underground | 43 | 1 | 1 |  |  |  |  |  |  |
| ASI-011 | Dum Dum Project | Asian Underground | 0 | 2 | 1 |  |  |  |  |  |  |
| ASI-025 | Rishi Rich | Asian Underground | 0 | 3 | 2 |  |  |  |  |  |  |
| ASI-010 | DJ Vix | Asian Underground | 0 | 1 | 1 |  |  |  |  |  |  |
| ASI-007 | Badmarsh | Asian Underground | 5 | 5 | 2 |  | Y | Y |  |  |  |
| ASI-017 | Juttla | Asian Underground | 0 | 4 | 1 |  |  |  |  |  |  |
| ASI-008 | Bandish Projekt | Asian Underground | 0 | 6 | 4 |  |  |  |  |  |  |


### E.8 Nearest neighbours (top-10) for every in-vocabulary source label, target English

| source_key | neighbours |
|---|---|
| cs:alternativní rock | en:alternative rock / en:alternative music / en:alternative metal / en:alternative pop / en:alternative r&b / en:alternative country / en:indie rock / en:experimental rock / en:indie pop / en:post grunge |
| cs:electronica | en:electronica / en:electronic music / en:ambient techno / en:electronic body music / en:electro industrial / en:techno / en:electropop / en:techno music / en:synthpop / en:indietronica |
| cs:elektronická hudba | en:electronic music / en:electronica / en:electroacoustic music / en:berlin school of electronic music / en:electronic rock / en:electronic dance music / en:experimental music / en:video game music / en:acoustic music / en:intelligent dance music |
| cs:experimentální hudba | en:experimental music / en:experimental pop / en:experimental rock / en:experimental metal / en:electroacoustic music / en:electronic music / en:contemporary classical music / en:post industrial music / en:classical music / en:minimalist music |
| cs:hip hop | en:hip hop music / en:rapping / en:hip hop / en:rap / en:rap music / en:hip house / en:hip hop soul / en:underground hip hop / en:comedy hip hop / en:hardcore hip hop |
| cs:house music | en:house music / en:big room house / en:deep house / en:ambient house / en:electro house / en:tech house / en:tropical house / en:hip house / en:future house / en:acid house |
| cs:jazz | en:jazz / en:jazz music / en:soul jazz / en:jazz funk / en:nu jazz / en:free jazz / en:acid jazz / en:folk jazz / en:jazz blues / en:latin jazz |
| cs:klasická hudba | en:classical music / en:contemporary classical music / en:european classical music / en:film score / en:popular music / en:film music / en:chamber music / en:experimental music / en:electroacoustic music / en:video game music |
| cs:latin pop | en:latin pop / en:pop latino / en:latin american music / en:latin music / en:latin rock / en:latin jazz / en:salsa music / en:merengue music / en:bachata / en:reggaeton |
| cs:pop music | en:pop music / en:pop / en:indie pop / en:pop rock / en:dance pop / en:sophisti pop / en:art pop / en:country pop / en:alternative pop / en:traditional pop music |
| cs:pop rock | en:pop rock / en:melodic rock / en:power pop / en:pop / en:pop music / en:indie pop / en:rock / en:rock music / en:alternative pop / en:psychedelic pop |
| cs:soft rock | en:soft rock / en:hard rock / en:rock / en:melodic rock / en:pop rock / en:rock music / en:power pop / en:blues rock / en:rock and roll / en:progressive rock |
| cs:taneční hudba | en:dance music / en:electronic dance music / en:alternative dance / en:dance pop / en:intelligent dance music / en:disco music / en:disco / en:dance rock / en:tango music / en:post disco |
| cs:techno | en:techno / en:techno music / en:minimal techno / en:ambient techno / en:electronica / en:tech house / en:acid techno / en:hardcore techno / en:electro house / en:electro |
| cs:trip hop | en:trip hop / en:hip hop soul / en:chill out music / en:underground hip hop / en:hip hop / en:downtempo / en:alternative hip hop / en:conscious hip hop / en:southern hip hop / en:hip hop music |
| cs:world music | en:world music / en:world fusion / en:electronic dance music / en:contemporary classical music / en:european classical music / en:music hall / en:classical music / en:folk jazz / en:traditional music / en:worldbeat |
| es:electropop | en:electropop / en:synthpop / en:electro / en:electro music / en:electroclash / en:futurepop / en:electronica / en:indietronica / en:europop / en:electropunk |
| es:electrónica | en:electronic music / en:electronica / en:electronic rock / en:berlin school of electronic music / en:electronic body music / en:ambient techno / en:electroacoustic music / en:electro industrial / en:industrial music / en:electronic dance music |
| es:jazz | en:jazz / en:jazz music / en:nu jazz / en:jazz funk / en:free jazz / en:soul jazz / en:vocal jazz / en:folk jazz / en:acid jazz / en:jazz rock |
| es:música clásica | en:classical music / en:contemporary classical music / en:european classical music / en:berlin school of electronic music / en:film score / en:orchestra / en:orchestral / en:film music / en:chamber music / en:opera |
| es:música electrónica | en:electronic music / en:berlin school of electronic music / en:electronica / en:electroacoustic music / en:electronic dance music / en:acoustic music / en:electronic rock / en:video game music / en:experimental music / en:intelligent dance music |
| es:música experimental | en:experimental music / en:experimental pop / en:experimental rock / en:experimental metal / en:electroacoustic music / en:classical music / en:contemporary classical music / en:electronic music / en:minimalist music / en:post industrial music |
| es:música house | en:house music / en:deep house / en:big room house / en:future house / en:electro house / en:ambient house / en:tech house / en:hip house / en:tropical house / en:acid house |
| es:pop | en:pop music / en:pop / en:indie pop / en:pop rock / en:sophisti pop / en:alternative pop / en:art pop / en:power pop / en:country pop / en:pop folk |
| es:pop latino | en:latin pop / en:pop latino / en:latin rock / en:latin american music / en:latin music / en:latin jazz / en:latin alternative / en:reggaeton / en:latin hip hop / en:rock en español |
| es:pop rap | en:pop rap / en:rap / en:rap music / en:rapping / en:hip hop music / en:pop / en:pop music / en:rap rock / en:political hip hop / en:dance pop |
| es:pop rock | en:pop rock / en:melodic rock / en:pop music / en:power pop / en:pop / en:indie pop / en:rock music / en:rock / en:alternative pop / en:psychedelic pop |
| es:r&b contemporáneo | en:contemporary r&b / en:r&b / en:urban contemporary / en:adult contemporary / en:adult contemporary music / en:urban music / en:j urban / en:contemporary classical music / en:rhythm and blues / en:sophisti pop |
| es:rap alternativo | en:alternative hip hop / en:underground hip hop / en:hip hop music / en:hip hop / en:rapping / en:conscious hip hop / en:hardcore hip hop / en:rap / en:political hip hop / en:rap music |
| es:reguetón | en:reggaeton / en:bachata / en:dancehall / en:ragga / en:cumbia / en:reggae / en:soca music / en:merengue music / en:moombahton / en:gangsta rap |
| es:rock alternativo | en:alternative rock / en:alternative music / en:alternative metal / en:alternative pop / en:alternative r&b / en:alternative country / en:indie rock / en:college rock / en:indie pop / en:post grunge |
| es:soft rock | en:soft rock / en:hard rock / en:melodic rock / en:rock / en:rock music / en:pop rock / en:progressive rock / en:power pop / en:album oriented rock / en:blues rock |
| es:techno | en:techno / en:techno music / en:minimal techno / en:ambient techno / en:electronica / en:acid techno / en:electro music / en:electro / en:electronic body music / en:tech house |
| es:trap | en:trap music / en:quiet storm / en:big beat / en:glitch / en:deep house / en:drum and bass / en:southern hip hop / en:swamp rock / en:glitch music / en:third stream |
| es:trip hop | en:trip hop / en:underground hip hop / en:alternative hip hop / en:hip hop soul / en:southern hip hop / en:hip hop / en:hip hop music / en:conscious hip hop / en:east coast hip hop / en:midwest hip hop |
| fr:electronica | en:electronica / en:electronic music / en:synthpop / en:ambient techno / en:electronic body music / en:indietronica / en:electropop / en:techno / en:ambient house / en:ambient music |
| fr:electropop | en:synthpop / en:electropop / en:electropunk / en:indietronica / en:europop / en:electroclash / en:futurepop / en:electronica / en:electro / en:indie pop |
| fr:house | en:house music / en:deep house / en:big room house / en:future house / en:tech house / en:electro house / en:tropical house / en:hip house / en:ambient house / en:uk garage |
| fr:jazz | en:jazz / en:jazz music / en:nu jazz / en:soul jazz / en:jazz funk / en:free jazz / en:acid jazz / en:folk jazz / en:jazz rock / en:jazz pop |
| fr:musique bretonne | en:folk music of ireland / en:celtic music / en:chanson / en:american folk music / en:celtic rock / en:traditional music / en:folk music / en:french rock / en:french pop music / en:french pop |
| fr:musique classique | en:classical music / en:contemporary classical music / en:european classical music / en:popular music / en:experimental music / en:chamber music / en:film score / en:opera / en:film music / en:traditional music |
| fr:musique de danse | en:dance music / en:electronic dance music / en:alternative dance / en:dance pop / en:intelligent dance music / en:tango music / en:disco music / en:dance rock / en:disco / en:flamenco |
| fr:musique du monde | en:world music / en:world fusion / en:contemporary classical music / en:video game music / en:classical music / en:music hall / en:european classical music / en:film music / en:new age music / en:childrens music |
| fr:musique expérimentale | en:experimental music / en:experimental pop / en:experimental rock / en:experimental metal / en:electroacoustic music / en:electronic music / en:contemporary classical music / en:classical music / en:post industrial music / en:musique concrète |
| fr:musique électronique | en:electronic music / en:electronica / en:berlin school of electronic music / en:electroacoustic music / en:electronic rock / en:electronic dance music / en:experimental music / en:video game music / en:acoustic music / en:electronic body music |
| fr:pop | en:pop music / en:pop / en:indie pop / en:pop rock / en:art pop / en:alternative pop / en:sophisti pop / en:dance pop / en:country pop / en:teen pop |
| fr:pop latino | en:latin pop / en:pop latino / en:latin american music / en:latin rock / en:latin music / en:latin jazz / en:latin alternative / en:latin hip hop / en:rock en español / en:reggaeton |
| fr:pop rap | en:pop rap / en:rap / en:rap music / en:hip hop music / en:rapping / en:pop / en:pop music / en:political hip hop / en:rap rock / en:dance pop |
| fr:pop rock | en:pop rock / en:melodic rock / en:power pop / en:pop / en:pop music / en:indie pop / en:rock / en:alternative pop / en:rock music / en:psychedelic pop |
| fr:ragga | en:ragga / en:dancehall / en:reggae / en:soca music / en:afrobeat / en:moombahton / en:reggae fusion / en:zouk / en:dub music / en:reggaeton |
| fr:reggaeton | en:reggaeton / en:bachata / en:dancehall / en:merengue music / en:cumbia / en:moombahton / en:ragga / en:soca music / en:reggae / en:zouk |
| fr:rnb contemporain | en:contemporary r&b / en:r&b / en:urban contemporary / en:urban music / en:hip hop soul / en:pop rap / en:hip house / en:hip hop / en:j urban / en:adult contemporary |
| fr:rock alternatif | en:alternative rock / en:alternative music / en:alternative metal / en:alternative pop / en:alternative r&b / en:indie rock / en:alternative country / en:indie pop / en:experimental rock / en:college rock |
| fr:soft rock | en:soft rock / en:hard rock / en:melodic rock / en:rock / en:rock music / en:pop rock / en:classic rock / en:power pop / en:rock & roll / en:progressive rock |
| fr:techno | en:techno / en:techno music / en:minimal techno / en:acid techno / en:ambient techno / en:electronica / en:tech house / en:hardcore techno / en:electro / en:electro music |
| fr:trip hop | en:trip hop / en:alternative hip hop / en:underground hip hop / en:hip hop / en:conscious hip hop / en:southern hip hop / en:downtempo / en:chill out music / en:hip hop soul / en:hip hop music |
| ja:エレクトロニカ | en:electronica / en:electronic music / en:ambient techno / en:techno / en:ambient house / en:electronic body music / en:synthpop / en:ambient music / en:techno music / en:electropop |
| ja:エレクトロポップ | en:electropop / en:synthpop / en:electroclash / en:electro / en:electro music / en:electropunk / en:downtempo / en:europop / en:electronica / en:indietronica |
| ja:ジャズ | en:jazz / en:jazz music / en:nu jazz / en:soul jazz / en:free jazz / en:jazz funk / en:folk jazz / en:jazz rap / en:acid jazz / en:latin jazz |
| ja:テクノ | en:techno / en:techno music / en:minimal techno / en:ambient techno / en:electronica / en:tech house / en:acid techno / en:electronic body music / en:electro / en:electro music |
| nl:alternatieve hiphop | en:alternative hip hop / en:hip hop music / en:hip hop / en:underground hip hop / en:conscious hip hop / en:rapping / en:hardcore hip hop / en:instrumental hip hop / en:rap / en:alternative r&b |
| nl:alternatieve rock | en:alternative rock / en:alternative music / en:alternative metal / en:alternative pop / en:alternative r&b / en:indie rock / en:college rock / en:alternative country / en:experimental rock / en:indie pop |
| nl:dance | en:electronic dance music / en:dance music / en:dance pop / en:alternative dance / en:intelligent dance music / en:electronic music / en:disco music / en:electronica / en:disco / en:techno music |
| nl:dancemuziek | en:electronic dance music / en:dance music / en:dance pop / en:electronica / en:alternative dance / en:electronic music / en:intelligent dance music / en:techno music / en:disco music / en:eurodance |
| nl:electropop | en:electropop / en:synthpop / en:electro / en:electro music / en:electroclash / en:electronica / en:electropunk / en:europop / en:futurepop / en:electronic rock |
| nl:elektronische muziek | en:electronic music / en:electronica / en:electronic rock / en:berlin school of electronic music / en:electroacoustic music / en:electronic dance music / en:acoustic music / en:experimental music / en:electronic body music / en:intelligent dance music |
| nl:experimentele muziek | en:experimental music / en:experimental pop / en:experimental rock / en:experimental metal / en:avant garde / en:avant garde music / en:electroacoustic music / en:contemporary classical music / en:avant garde jazz / en:electronic music |
| nl:hiphop | en:hip hop music / en:rapping / en:hip hop / en:rap / en:rap music / en:underground hip hop / en:alternative hip hop / en:conscious hip hop / en:comedy hip hop / en:latin hip hop |
| nl:jazz | en:jazz / en:jazz music / en:nu jazz / en:soul jazz / en:jazz funk / en:free jazz / en:folk jazz / en:acid jazz / en:jazz pop / en:jazz rock |
| nl:klassieke muziek | en:classical music / en:european classical music / en:contemporary classical music / en:popular music / en:experimental music / en:traditional music / en:film score / en:chamber music / en:world music / en:opera |
| nl:latin pop | en:latin pop / en:pop latino / en:latin rock / en:latin music / en:latin american music / en:latin jazz / en:latin alternative / en:latin hip hop / en:reggaeton / en:rock en español |
| nl:moderne r&b | en:contemporary r&b / en:urban contemporary / en:adult contemporary music / en:contemporary classical music / en:adult contemporary / en:urban music / en:j urban / en:european classical music / en:classical music / en:alternative r&b |
| nl:popmuziek | en:pop music / en:pop / en:indie pop / en:art pop / en:pop rock / en:alternative pop / en:singer songwriter / en:pop folk / en:pop rap / en:teen pop |
| nl:poprock | en:pop rock / en:melodic rock / en:indie pop / en:power pop / en:pop music / en:pop / en:alternative pop / en:rock / en:rock music / en:psychedelic pop |
| nl:softrock | en:soft rock / en:hard rock / en:melodic rock / en:rock / en:rock music / en:pop rock / en:progressive rock / en:album oriented rock / en:blues rock / en:rock & roll |
| nl:techno | en:techno / en:techno music / en:minimal techno / en:acid techno / en:ambient techno / en:electronica / en:electro / en:electro music / en:tech house / en:hardcore techno |
| nl:trap | en:trap music / en:big beat / en:glitch / en:big room house / en:quiet storm / en:third stream / en:drum and bass / en:chamber pop / en:future house / en:southern hip hop |
| nl:triphop | en:trip hop / en:downtempo / en:chill out music / en:alternative hip hop / en:underground hip hop / en:conscious hip hop / en:ambient house / en:hip hop / en:hip hop soul / en:breakbeat |
| nl:wereldmuziek | en:world music / en:world fusion / en:contemporary classical music / en:electronic dance music / en:worldbeat / en:classical music / en:european classical music / en:folk jazz / en:electroacoustic music / en:traditional music |


## F. E4: LLM annotator


### F.1 Accuracy, subset = all (top-1, any-of-k with 95% Wilson CI, abstention)

| model | mode | case | n_artists | n_uncertain | n | top1 | top1_ci | any_k | any_k_ci | abstention |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-sonnet-5.5 | a | Amapiano | 68 | 0 | 68 | 0.397 | (np.float64(0.28928521841697113), np.float64(0.5158416161746859)) | 0.456 | (np.float64(0.3430469069536447), np.float64(0.5734360221570655)) | 0.456 |
| anthropic/claude-sonnet-5.5 | a | Neoperreo | 36 | 0 | 36 | 0.111 | (np.float64(0.04406568908741834), np.float64(0.2531512901503632)) | 0.111 | (np.float64(0.04406568908741834), np.float64(0.2531512901503632)) | 0.778 |
| anthropic/claude-sonnet-5.5 | a | Kyiv | 34 | 19 | 15 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 1 |
| anthropic/claude-sonnet-5.5 | a | Asian Underground | 30 | 4 | 26 | 0.423 | (np.float64(0.255441899027294), np.float64(0.6105170307888017)) | 0.423 | (np.float64(0.255441899027294), np.float64(0.6105170307888017)) | 0.346 |
| anthropic/claude-sonnet-5.5 | a | Mahraganat | 19 | 1 | 18 | 0.222 | (np.float64(0.09000781913382), np.float64(0.4521502645230549)) | 0.222 | (np.float64(0.09000781913382), np.float64(0.4521502645230549)) | 0.778 |
| anthropic/claude-sonnet-5.5 | a | ALL | 187 | 24 | 163 | 0.282 | (np.float64(0.2187445881073114), np.float64(0.3557020726775288)) | 0.307 | (np.float64(0.2410822154387965), np.float64(0.3813141173702871)) | 0.595 |
| anthropic/claude-sonnet-5.5 | b | Amapiano | 68 | 0 | 68 | 0.412 | (np.float64(0.3025783771245051), np.float64(0.5303874810969154)) | 0.441 | (np.float64(0.329460449863809), np.float64(0.559183455617138)) | 0.485 |
| anthropic/claude-sonnet-5.5 | b | Neoperreo | 36 | 0 | 36 | 0.250 | (np.float64(0.13750323839225387), np.float64(0.41070767683203424)) | 0.278 | (np.float64(0.15848170025813796), np.float64(0.43992800216345146)) | 0.611 |
| anthropic/claude-sonnet-5.5 | b | Kyiv | 34 | 19 | 15 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 1 |
| anthropic/claude-sonnet-5.5 | b | Asian Underground | 30 | 4 | 26 | 0.385 | (np.float64(0.22428359511834428), np.float64(0.5746547996057992)) | 0.423 | (np.float64(0.255441899027294), np.float64(0.6105170307888017)) | 0.385 |
| anthropic/claude-sonnet-5.5 | b | Mahraganat | 19 | 1 | 18 | 0.222 | (np.float64(0.09000781913382), np.float64(0.4521502645230549)) | 0.222 | (np.float64(0.09000781913382), np.float64(0.4521502645230549)) | 0.722 |
| anthropic/claude-sonnet-5.5 | b | ALL | 187 | 24 | 163 | 0.313 | (np.float64(0.24670258315528393), np.float64(0.3876811676598606)) | 0.337 | (np.float64(0.2693211699677026), np.float64(0.4130122528716852)) | 0.571 |
| google/gemini-3.8-flash | a | Amapiano | 68 | 0 | 68 | 0.868 | (np.float64(0.7671972303295147), np.float64(0.9287783604145667)) | 0.912 | (np.float64(0.8205602176535453), np.float64(0.958932443979826)) | 0.029 |
| google/gemini-3.8-flash | a | Neoperreo | 36 | 0 | 36 | 0.361 | (np.float64(0.2247538679218132), np.float64(0.5242521960916802)) | 0.583 | (np.float64(0.4219996966427768), np.float64(0.7285966649491271)) | 0.250 |
| google/gemini-3.8-flash | a | Kyiv | 34 | 19 | 15 | 0.067 | (np.float64(0.011866588606194856), np.float64(0.2981707755242399)) | 0.200 | (np.float64(0.07047420643610414), np.float64(0.4518593533465045)) | 0.333 |
| google/gemini-3.8-flash | a | Asian Underground | 30 | 4 | 26 | 0.462 | (np.float64(0.28755582695234905), np.float64(0.6454236379556988)) | 0.538 | (np.float64(0.3545763620443012), np.float64(0.712444173047651)) | 0.115 |
| google/gemini-3.8-flash | a | Mahraganat | 19 | 1 | 18 | 0.611 | (np.float64(0.3861866858065617), np.float64(0.7969500807306884)) | 0.722 | (np.float64(0.49126922453805477), np.float64(0.8750043085364452)) | 0.111 |
| google/gemini-3.8-flash | a | ALL | 187 | 24 | 163 | 0.589 | (np.float64(0.5122204610243962), np.float64(0.661597100063486)) | 0.693 | (np.float64(0.6186858826297129), np.float64(0.7589177845612035)) | 0.129 |
| google/gemini-3.8-flash | b | Amapiano | 68 | 0 | 68 | 0.809 | (np.float64(0.6998913522432758), np.float64(0.8847281439817526)) | 0.897 | (np.float64(0.8024187647817829), np.float64(0.9492348732218252)) | 0.029 |
| google/gemini-3.8-flash | b | Neoperreo | 36 | 0 | 36 | 0.361 | (np.float64(0.2247538679218132), np.float64(0.5242521960916802)) | 0.556 | (np.float64(0.3958078731600341), np.float64(0.7045897012345685)) | 0.278 |
| google/gemini-3.8-flash | b | Kyiv | 34 | 19 | 15 | 0.067 | (np.float64(0.011866588606194856), np.float64(0.2981707755242399)) | 0.200 | (np.float64(0.07047420643610414), np.float64(0.4518593533465045)) | 0.400 |
| google/gemini-3.8-flash | b | Asian Underground | 30 | 4 | 26 | 0.538 | (np.float64(0.3545763620443012), np.float64(0.712444173047651)) | 0.615 | (np.float64(0.42534520039420076), np.float64(0.7757164048816557)) | 0.115 |
| google/gemini-3.8-flash | b | Mahraganat | 19 | 1 | 18 | 0.667 | (np.float64(0.4374906934425036), np.float64(0.8372144563633714)) | 0.778 | (np.float64(0.5478497354769452), np.float64(0.90999218086618)) | 0.167 |
| google/gemini-3.8-flash | b | ALL | 187 | 24 | 163 | 0.583 | (np.float64(0.5060682150667803), np.float64(0.6557619280150409)) | 0.699 | (np.float64(0.6250670728683696), np.float64(0.7645240123286077)) | 0.147 |
| mistralai/mistral-large-4-0 | a | Amapiano | 68 | 0 | 68 | 0.235 | (np.float64(0.1503436437092872), np.float64(0.34855393095497417)) | 0.265 | (np.float64(0.17449602975254203), np.float64(0.3800795921712458)) | 0.221 |
| mistralai/mistral-large-4-0 | a | Neoperreo | 36 | 0 | 36 | 0.056 | (np.float64(0.015369663767066846), np.float64(0.18144974107611211)) | 0.056 | (np.float64(0.015369663767066846), np.float64(0.18144974107611211)) | 0.361 |
| mistralai/mistral-large-4-0 | a | Kyiv | 34 | 19 | 15 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0.600 |
| mistralai/mistral-large-4-0 | a | Asian Underground | 30 | 4 | 26 | 0.154 | (np.float64(0.06149933998929477), np.float64(0.33531584418313565)) | 0.231 | (np.float64(0.11033699683676687), np.float64(0.42051925751956787)) | 0.231 |
| mistralai/mistral-large-4-0 | a | Mahraganat | 19 | 1 | 18 | 0.111 | (np.float64(0.031018868453582787), np.float64(0.3280024486660421)) | 0.167 | (np.float64(0.05836470400465757), np.float64(0.39222499638359243)) | 0.333 |
| mistralai/mistral-large-4-0 | a | ALL | 187 | 24 | 163 | 0.147 | (np.float64(0.10098301731863049), np.float64(0.2097404473328713)) | 0.178 | (np.float64(0.12682630361869113), np.float64(0.24383425106311485)) | 0.301 |
| mistralai/mistral-large-4-0 | b | Amapiano | 68 | 0 | 68 | 0.338 | (np.float64(0.2371409124378905), np.float64(0.4566298276347137)) | 0.368 | (np.float64(0.26300294660514806), np.float64(0.48644584072698266)) | 0.324 |
| mistralai/mistral-large-4-0 | b | Neoperreo | 36 | 0 | 36 | 0.194 | (np.float64(0.09752972019453349), np.float64(0.350283620635152)) | 0.194 | (np.float64(0.09752972019453349), np.float64(0.350283620635152)) | 0.472 |
| mistralai/mistral-large-4-0 | b | Kyiv | 34 | 19 | 15 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0.133 | (np.float64(0.0373604698913593), np.float64(0.3788249920651624)) | 0.533 |
| mistralai/mistral-large-4-0 | b | Asian Underground | 30 | 4 | 26 | 0.231 | (np.float64(0.11033699683676687), np.float64(0.42051925751956787)) | 0.269 | (np.float64(0.13704275525067386), np.float64(0.46083403419761304)) | 0.385 |
| mistralai/mistral-large-4-0 | b | Mahraganat | 19 | 1 | 18 | 0.167 | (np.float64(0.05836470400465757), np.float64(0.39222499638359243)) | 0.167 | (np.float64(0.05836470400465757), np.float64(0.39222499638359243)) | 0.444 |
| mistralai/mistral-large-4-0 | b | ALL | 187 | 24 | 163 | 0.239 | (np.float64(0.18025156511864232), np.float64(0.31028316962377206)) | 0.270 | (np.float64(0.20766577217386342), np.float64(0.3428060525988552)) | 0.399 |
| openai/gpt-5.4-mini | a | Amapiano | 68 | 0 | 68 | 0.691 | (np.float64(0.5736296438762007), np.float64(0.7882776633107216)) | 0.735 | (np.float64(0.6199204078287541), np.float64(0.825503970247458)) | 0.147 |
| openai/gpt-5.4-mini | a | Neoperreo | 36 | 0 | 36 | 0.111 | (np.float64(0.04406568908741834), np.float64(0.2531512901503632)) | 0.194 | (np.float64(0.09752972019453349), np.float64(0.350283620635152)) | 0.417 |
| openai/gpt-5.4-mini | a | Kyiv | 34 | 19 | 15 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0.933 |
| openai/gpt-5.4-mini | a | Asian Underground | 30 | 4 | 26 | 0.423 | (np.float64(0.255441899027294), np.float64(0.6105170307888017)) | 0.423 | (np.float64(0.255441899027294), np.float64(0.6105170307888017)) | 0.346 |
| openai/gpt-5.4-mini | a | Mahraganat | 19 | 1 | 18 | 0.389 | (np.float64(0.20304991926931162), np.float64(0.6138133141934384)) | 0.389 | (np.float64(0.20304991926931162), np.float64(0.6138133141934384)) | 0.500 |
| openai/gpt-5.4-mini | a | ALL | 187 | 24 | 163 | 0.423 | (np.float64(0.3500848681946965), np.float64(0.500072406729543)) | 0.460 | (np.float64(0.385406334688541), np.float64(0.5366754482720636)) | 0.350 |
| openai/gpt-5.4-mini | b | Amapiano | 68 | 0 | 68 | 0.662 | (np.float64(0.5433701723652863), np.float64(0.7628590875621094)) | 0.676 | (np.float64(0.5584427498007829), np.float64(0.7756255337563762)) | 0.235 |
| openai/gpt-5.4-mini | b | Neoperreo | 36 | 0 | 36 | 0.250 | (np.float64(0.13750323839225387), np.float64(0.41070767683203424)) | 0.250 | (np.float64(0.13750323839225387), np.float64(0.41070767683203424)) | 0.444 |
| openai/gpt-5.4-mini | b | Kyiv | 34 | 19 | 15 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0.933 |
| openai/gpt-5.4-mini | b | Asian Underground | 30 | 4 | 26 | 0.385 | (np.float64(0.22428359511834428), np.float64(0.5746547996057992)) | 0.423 | (np.float64(0.255441899027294), np.float64(0.6105170307888017)) | 0.308 |
| openai/gpt-5.4-mini | b | Mahraganat | 19 | 1 | 18 | 0.167 | (np.float64(0.05836470400465757), np.float64(0.39222499638359243)) | 0.333 | (np.float64(0.1627855436366286), np.float64(0.5625093065574964)) | 0.611 |
| openai/gpt-5.4-mini | b | ALL | 187 | 24 | 163 | 0.411 | (np.float64(0.338402899936514), np.float64(0.48777953897560383)) | 0.442 | (np.float64(0.3676943488988734), np.float64(0.5184251800435487)) | 0.399 |


### F.1 Accuracy, subset = with_mbid (top-1, any-of-k with 95% Wilson CI, abstention)

| model | mode | case | n_artists | n_uncertain | n | top1 | top1_ci | any_k | any_k_ci | abstention |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-sonnet-5.5 | a | Amapiano | 68 | 0 | 32 | 0.562 | (np.float64(0.3932530203122613), np.float64(0.7183491403055682)) | 0.625 | (np.float64(0.45254100589525126), np.float64(0.7706633153404079)) | 0.375 |
| anthropic/claude-sonnet-5.5 | a | Neoperreo | 36 | 0 | 23 | 0.174 | (np.float64(0.06978540350612772), np.float64(0.37138054785295666)) | 0.174 | (np.float64(0.06978540350612772), np.float64(0.37138054785295666)) | 0.739 |
| anthropic/claude-sonnet-5.5 | a | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 1 |
| anthropic/claude-sonnet-5.5 | a | Asian Underground | 30 | 4 | 25 | 0.440 | (np.float64(0.2666537494700256), np.float64(0.6293298298043557)) | 0.440 | (np.float64(0.2666537494700256), np.float64(0.6293298298043557)) | 0.360 |
| anthropic/claude-sonnet-5.5 | a | Mahraganat | 19 | 1 | 4 | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0.250 |
| anthropic/claude-sonnet-5.5 | a | ALL | 187 | 24 | 95 | 0.379 | (np.float64(0.28789651358466833), np.float64(0.4794079412197865)) | 0.400 | (np.float64(0.30722742667775993), np.float64(0.5005458185954855)) | 0.526 |
| anthropic/claude-sonnet-5.5 | b | Amapiano | 68 | 0 | 32 | 0.594 | (np.float64(0.4225972657298823), np.float64(0.744805975196862)) | 0.625 | (np.float64(0.45254100589525126), np.float64(0.7706633153404079)) | 0.375 |
| anthropic/claude-sonnet-5.5 | b | Neoperreo | 36 | 0 | 23 | 0.391 | (np.float64(0.22157377982382145), np.float64(0.5921482039625402)) | 0.435 | (np.float64(0.25634368332198654), np.float64(0.6318895069498304)) | 0.478 |
| anthropic/claude-sonnet-5.5 | b | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 1 |
| anthropic/claude-sonnet-5.5 | b | Asian Underground | 30 | 4 | 25 | 0.400 | (np.float64(0.23403057664190918), np.float64(0.5926087221487266)) | 0.440 | (np.float64(0.2666537494700256), np.float64(0.6293298298043557)) | 0.360 |
| anthropic/claude-sonnet-5.5 | b | Mahraganat | 19 | 1 | 4 | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0 |
| anthropic/claude-sonnet-5.5 | b | ALL | 187 | 24 | 95 | 0.432 | (np.float64(0.336556700478959), np.float64(0.5319197304974721)) | 0.463 | (np.float64(0.3662747420659421), np.float64(0.5629048746136747)) | 0.453 |
| google/gemini-3.8-flash | a | Amapiano | 68 | 0 | 32 | 0.938 | (np.float64(0.7985253275199642), np.float64(0.9826897968048427)) | 0.969 | (np.float64(0.8425539219962727), np.float64(0.9944622826374491)) | 0.031 |
| google/gemini-3.8-flash | a | Neoperreo | 36 | 0 | 23 | 0.478 | (np.float64(0.2923686953994572), np.float64(0.6703757013578151)) | 0.739 | (np.float64(0.5352960945624944), np.float64(0.8745155411075104)) | 0.174 |
| google/gemini-3.8-flash | a | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0.091 | (np.float64(0.01623175226282597), np.float64(0.3773646254862038)) | 0.364 |
| google/gemini-3.8-flash | a | Asian Underground | 30 | 4 | 25 | 0.440 | (np.float64(0.2666537494700256), np.float64(0.6293298298043557)) | 0.520 | (np.float64(0.334982179531473), np.float64(0.6996899607103998)) | 0.120 |
| google/gemini-3.8-flash | a | Mahraganat | 19 | 1 | 4 | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0 |
| google/gemini-3.8-flash | a | ALL | 187 | 24 | 95 | 0.579 | (np.float64(0.4784945348956803), np.float64(0.673263429362284)) | 0.684 | (np.float64(0.585132797889047), np.float64(0.7689691187128695)) | 0.126 |
| google/gemini-3.8-flash | b | Amapiano | 68 | 0 | 32 | 0.906 | (np.float64(0.7578150066422116), np.float64(0.9675990373736805)) | 0.938 | (np.float64(0.7985253275199642), np.float64(0.9826897968048427)) | 0.031 |
| google/gemini-3.8-flash | b | Neoperreo | 36 | 0 | 23 | 0.478 | (np.float64(0.2923686953994572), np.float64(0.6703757013578151)) | 0.696 | (np.float64(0.49133870939427393), np.float64(0.8439617197902755)) | 0.217 |
| google/gemini-3.8-flash | b | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0.182 | (np.float64(0.05136660067100063), np.float64(0.4769861375782448)) | 0.455 |
| google/gemini-3.8-flash | b | Asian Underground | 30 | 4 | 25 | 0.520 | (np.float64(0.334982179531473), np.float64(0.6996899607103998)) | 0.600 | (np.float64(0.40739127785127344), np.float64(0.7659694233580909)) | 0.120 |
| google/gemini-3.8-flash | b | Mahraganat | 19 | 1 | 4 | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 1 | (np.float64(0.5100999795960008), np.float64(1.0)) | 0 |
| google/gemini-3.8-flash | b | ALL | 187 | 24 | 95 | 0.589 | (np.float64(0.4889523520569727), np.float64(0.6830400074353867)) | 0.705 | (np.float64(0.6070487055586042), np.float64(0.7875220015121027)) | 0.147 |
| mistralai/mistral-large-4-0 | a | Amapiano | 68 | 0 | 32 | 0.344 | (np.float64(0.20410233354328552), np.float64(0.5168922649121406)) | 0.344 | (np.float64(0.20410233354328552), np.float64(0.5168922649121406)) | 0.188 |
| mistralai/mistral-large-4-0 | a | Neoperreo | 36 | 0 | 23 | 0.087 | (np.float64(0.02417949540723341), np.float64(0.2679640429809402)) | 0.087 | (np.float64(0.02417949540723341), np.float64(0.2679640429809402)) | 0.217 |
| mistralai/mistral-large-4-0 | a | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0.636 |
| mistralai/mistral-large-4-0 | a | Asian Underground | 30 | 4 | 25 | 0.160 | (np.float64(0.06403347608577989), np.float64(0.34654013980238163)) | 0.200 | (np.float64(0.08860454100652487), np.float64(0.3913133553653824)) | 0.240 |
| mistralai/mistral-large-4-0 | a | Mahraganat | 19 | 1 | 4 | 0.500 | (np.float64(0.15003570882017148), np.float64(0.8499642911798285)) | 0.500 | (np.float64(0.15003570882017148), np.float64(0.8499642911798285)) | 0.250 |
| mistralai/mistral-large-4-0 | a | ALL | 187 | 24 | 95 | 0.200 | (np.float64(0.13194444444444448), np.float64(0.2913752913752914)) | 0.211 | (np.float64(0.14062079660997456), np.float64(0.30293333444415654)) | 0.263 |
| mistralai/mistral-large-4-0 | b | Amapiano | 68 | 0 | 32 | 0.500 | (np.float64(0.33630614316859386), np.float64(0.6636938568314061)) | 0.500 | (np.float64(0.33630614316859386), np.float64(0.6636938568314061)) | 0.188 |
| mistralai/mistral-large-4-0 | b | Neoperreo | 36 | 0 | 23 | 0.304 | (np.float64(0.15603828020972454), np.float64(0.5086612906057261)) | 0.304 | (np.float64(0.15603828020972454), np.float64(0.5086612906057261)) | 0.261 |
| mistralai/mistral-large-4-0 | b | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0.182 | (np.float64(0.05136660067100063), np.float64(0.4769861375782448)) | 0.364 |
| mistralai/mistral-large-4-0 | b | Asian Underground | 30 | 4 | 25 | 0.240 | (np.float64(0.11496157730326725), np.float64(0.43430059955238565)) | 0.280 | (np.float64(0.1428367383738157), np.float64(0.47576971896558296)) | 0.400 |
| mistralai/mistral-large-4-0 | b | Mahraganat | 19 | 1 | 4 | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0.750 | (np.float64(0.3006360524426366), np.float64(0.9544139373553637)) | 0 |
| mistralai/mistral-large-4-0 | b | ALL | 187 | 24 | 95 | 0.337 | (np.float64(0.24979108845799552), np.float64(0.43657578540887837)) | 0.368 | (np.float64(0.2782994396773112), np.float64(0.4687706198927484)) | 0.274 |
| openai/gpt-5.4-mini | a | Amapiano | 68 | 0 | 32 | 0.781 | (np.float64(0.6124466920955516), np.float64(0.8897630306846815)) | 0.812 | (np.float64(0.6469050424507756), np.float64(0.9111057606383721)) | 0.094 |
| openai/gpt-5.4-mini | a | Neoperreo | 36 | 0 | 23 | 0.174 | (np.float64(0.06978540350612772), np.float64(0.37138054785295666)) | 0.217 | (np.float64(0.09663835601719065), np.float64(0.4190388018273492)) | 0.304 |
| openai/gpt-5.4-mini | a | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 1 |
| openai/gpt-5.4-mini | a | Asian Underground | 30 | 4 | 25 | 0.400 | (np.float64(0.23403057664190918), np.float64(0.5926087221487266)) | 0.400 | (np.float64(0.23403057664190918), np.float64(0.5926087221487266)) | 0.360 |
| openai/gpt-5.4-mini | a | Mahraganat | 19 | 1 | 4 | 1 | (np.float64(0.5100999795960008), np.float64(1.0)) | 1 | (np.float64(0.5100999795960008), np.float64(1.0)) | 0 |
| openai/gpt-5.4-mini | a | ALL | 187 | 24 | 95 | 0.453 | (np.float64(0.3563260915726527), np.float64(0.5526191298725689)) | 0.474 | (np.float64(0.37626571872029346), np.float64(0.5731482931937185)) | 0.316 |
| openai/gpt-5.4-mini | b | Amapiano | 68 | 0 | 32 | 0.844 | (np.float64(0.6824550744643347), np.float64(0.9313568089337279)) | 0.844 | (np.float64(0.6824550744643347), np.float64(0.9313568089337279)) | 0.125 |
| openai/gpt-5.4-mini | b | Neoperreo | 36 | 0 | 23 | 0.391 | (np.float64(0.22157377982382145), np.float64(0.5921482039625402)) | 0.391 | (np.float64(0.22157377982382145), np.float64(0.5921482039625402)) | 0.304 |
| openai/gpt-5.4-mini | b | Kyiv | 34 | 19 | 11 | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 0 | (np.float64(2.7755575615628914e-17), np.float64(0.2588400172488141)) | 1 |
| openai/gpt-5.4-mini | b | Asian Underground | 30 | 4 | 25 | 0.360 | (np.float64(0.20247656431735636), np.float64(0.5548184539895337)) | 0.400 | (np.float64(0.23403057664190918), np.float64(0.5926087221487266)) | 0.320 |
| openai/gpt-5.4-mini | b | Mahraganat | 19 | 1 | 4 | 0.250 | (np.float64(0.045586062644636216), np.float64(0.6993639475573634)) | 1 | (np.float64(0.5100999795960008), np.float64(1.0)) | 0 |
| openai/gpt-5.4-mini | b | ALL | 187 | 24 | 95 | 0.484 | (np.float64(0.38629885886325244), np.float64(0.5833495482851548)) | 0.526 | (np.float64(0.4268517068062815), np.float64(0.6237342812797065)) | 0.316 |


### F.1 Accuracy, subset = no_mbid (top-1, any-of-k with 95% Wilson CI, abstention)

| model | mode | case | n_artists | n_uncertain | n | top1 | top1_ci | any_k | any_k_ci | abstention |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-sonnet-5.5 | a | Amapiano | 68 | 0 | 36 | 0.250 | (np.float64(0.13750323839225387), np.float64(0.41070767683203424)) | 0.306 | (np.float64(0.18004270282805354), np.float64(0.46856578679083716)) | 0.528 |
| anthropic/claude-sonnet-5.5 | a | Neoperreo | 36 | 0 | 13 | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0.846 |
| anthropic/claude-sonnet-5.5 | a | Kyiv | 34 | 19 | 4 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 1 |
| anthropic/claude-sonnet-5.5 | a | Asian Underground | 30 | 4 | 1 | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 0 |
| anthropic/claude-sonnet-5.5 | a | Mahraganat | 19 | 1 | 14 | 0.071 | (np.float64(0.012721886112291636), np.float64(0.3146926955395781)) | 0.071 | (np.float64(0.012721886112291636), np.float64(0.3146926955395781)) | 0.929 |
| anthropic/claude-sonnet-5.5 | a | ALL | 187 | 24 | 68 | 0.147 | (np.float64(0.08188729839104542), np.float64(0.2499761344946364)) | 0.176 | (np.float64(0.10393485385088719), np.float64(0.28360662629432115)) | 0.691 |
| anthropic/claude-sonnet-5.5 | b | Amapiano | 68 | 0 | 36 | 0.250 | (np.float64(0.13750323839225387), np.float64(0.41070767683203424)) | 0.278 | (np.float64(0.15848170025813796), np.float64(0.43992800216345146)) | 0.583 |
| anthropic/claude-sonnet-5.5 | b | Neoperreo | 36 | 0 | 13 | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0.846 |
| anthropic/claude-sonnet-5.5 | b | Kyiv | 34 | 19 | 4 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 1 |
| anthropic/claude-sonnet-5.5 | b | Asian Underground | 30 | 4 | 1 | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 1 |
| anthropic/claude-sonnet-5.5 | b | Mahraganat | 19 | 1 | 14 | 0.071 | (np.float64(0.012721886112291636), np.float64(0.3146926955395781)) | 0.071 | (np.float64(0.012721886112291636), np.float64(0.3146926955395781)) | 0.929 |
| anthropic/claude-sonnet-5.5 | b | ALL | 187 | 24 | 68 | 0.147 | (np.float64(0.08188729839104542), np.float64(0.2499761344946364)) | 0.162 | (np.float64(0.09279997195749148), np.float64(0.2669024845579536)) | 0.735 |
| google/gemini-3.8-flash | a | Amapiano | 68 | 0 | 36 | 0.806 | (np.float64(0.6497163793648479), np.float64(0.9024702798054665)) | 0.861 | (np.float64(0.7134014871960681), np.float64(0.9391827463688489)) | 0.028 |
| google/gemini-3.8-flash | a | Neoperreo | 36 | 0 | 13 | 0.154 | (np.float64(0.04325726318273798), np.float64(0.4223517050863101)) | 0.308 | (np.float64(0.12680497161618087), np.float64(0.5763111218666236)) | 0.385 |
| google/gemini-3.8-flash | a | Kyiv | 34 | 19 | 4 | 0.250 | (np.float64(0.045586062644636216), np.float64(0.6993639475573634)) | 0.500 | (np.float64(0.15003570882017148), np.float64(0.8499642911798285)) | 0.250 |
| google/gemini-3.8-flash | a | Asian Underground | 30 | 4 | 1 | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 0 |
| google/gemini-3.8-flash | a | Mahraganat | 19 | 1 | 14 | 0.571 | (np.float64(0.3259026690286936), np.float64(0.7861949006959948)) | 0.714 | (np.float64(0.4535045882751561), np.float64(0.882788120898909)) | 0.143 |
| google/gemini-3.8-flash | a | ALL | 187 | 24 | 68 | 0.603 | (np.float64(0.4841583838253139), np.float64(0.7107147815830288)) | 0.706 | (np.float64(0.5889349573627328), np.float64(0.8008113734539529)) | 0.132 |
| google/gemini-3.8-flash | b | Amapiano | 68 | 0 | 36 | 0.722 | (np.float64(0.5600719978365485), np.float64(0.841518299741862)) | 0.861 | (np.float64(0.7134014871960681), np.float64(0.9391827463688489)) | 0.028 |
| google/gemini-3.8-flash | b | Neoperreo | 36 | 0 | 13 | 0.154 | (np.float64(0.04325726318273798), np.float64(0.4223517050863101)) | 0.308 | (np.float64(0.12680497161618087), np.float64(0.5763111218666236)) | 0.385 |
| google/gemini-3.8-flash | b | Kyiv | 34 | 19 | 4 | 0.250 | (np.float64(0.045586062644636216), np.float64(0.6993639475573634)) | 0.250 | (np.float64(0.045586062644636216), np.float64(0.6993639475573634)) | 0.250 |
| google/gemini-3.8-flash | b | Asian Underground | 30 | 4 | 1 | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 0 |
| google/gemini-3.8-flash | b | Mahraganat | 19 | 1 | 14 | 0.643 | (np.float64(0.3876400468214042), np.float64(0.8365550926279727)) | 0.714 | (np.float64(0.4535045882751561), np.float64(0.882788120898909)) | 0.214 |
| google/gemini-3.8-flash | b | ALL | 187 | 24 | 68 | 0.574 | (np.float64(0.455165693769645), np.float64(0.6840294243791712)) | 0.691 | (np.float64(0.5736296438762007), np.float64(0.7882776633107216)) | 0.147 |
| mistralai/mistral-large-4-0 | a | Amapiano | 68 | 0 | 36 | 0.139 | (np.float64(0.060817253631150966), np.float64(0.2865985128039319)) | 0.194 | (np.float64(0.09752972019453349), np.float64(0.350283620635152)) | 0.250 |
| mistralai/mistral-large-4-0 | a | Neoperreo | 36 | 0 | 13 | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0.615 |
| mistralai/mistral-large-4-0 | a | Kyiv | 34 | 19 | 4 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.500 |
| mistralai/mistral-large-4-0 | a | Asian Underground | 30 | 4 | 1 | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 0 |
| mistralai/mistral-large-4-0 | a | Mahraganat | 19 | 1 | 14 | 0 | (np.float64(0.0), np.float64(0.21531701192718142)) | 0.071 | (np.float64(0.012721886112291636), np.float64(0.3146926955395781)) | 0.357 |
| mistralai/mistral-large-4-0 | a | ALL | 187 | 24 | 68 | 0.074 | (np.float64(0.03181437515487155), np.float64(0.160853939581994)) | 0.132 | (np.float64(0.07122163958543325), np.float64(0.2328027696704853)) | 0.353 |
| mistralai/mistral-large-4-0 | b | Amapiano | 68 | 0 | 36 | 0.194 | (np.float64(0.09752972019453349), np.float64(0.350283620635152)) | 0.250 | (np.float64(0.13750323839225387), np.float64(0.41070767683203424)) | 0.444 |
| mistralai/mistral-large-4-0 | b | Neoperreo | 36 | 0 | 13 | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0.846 |
| mistralai/mistral-large-4-0 | b | Kyiv | 34 | 19 | 4 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 1 |
| mistralai/mistral-large-4-0 | b | Asian Underground | 30 | 4 | 1 | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 0 |
| mistralai/mistral-large-4-0 | b | Mahraganat | 19 | 1 | 14 | 0 | (np.float64(0.0), np.float64(0.21531701192718142)) | 0 | (np.float64(0.0), np.float64(0.21531701192718142)) | 0.571 |
| mistralai/mistral-large-4-0 | b | ALL | 187 | 24 | 68 | 0.103 | (np.float64(0.05076512677817478), np.float64(0.19758123521821724)) | 0.132 | (np.float64(0.07122163958543325), np.float64(0.2328027696704853)) | 0.574 |
| openai/gpt-5.4-mini | a | Amapiano | 68 | 0 | 36 | 0.611 | (np.float64(0.4486417029674347), np.float64(0.7521534458217705)) | 0.667 | (np.float64(0.5033369709296683), np.float64(0.7978557522541395)) | 0.194 |
| openai/gpt-5.4-mini | a | Neoperreo | 36 | 0 | 13 | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0.154 | (np.float64(0.04325726318273798), np.float64(0.4223517050863101)) | 0.615 |
| openai/gpt-5.4-mini | a | Kyiv | 34 | 19 | 4 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.750 |
| openai/gpt-5.4-mini | a | Asian Underground | 30 | 4 | 1 | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 0 |
| openai/gpt-5.4-mini | a | Mahraganat | 19 | 1 | 14 | 0.214 | (np.float64(0.0757124833691637), np.float64(0.4758972377320828)) | 0.214 | (np.float64(0.0757124833691637), np.float64(0.4758972377320828)) | 0.643 |
| openai/gpt-5.4-mini | a | ALL | 187 | 24 | 68 | 0.382 | (np.float64(0.2760927529710457), np.float64(0.5011950579908482)) | 0.441 | (np.float64(0.329460449863809), np.float64(0.559183455617138)) | 0.397 |
| openai/gpt-5.4-mini | b | Amapiano | 68 | 0 | 36 | 0.500 | (np.float64(0.34474067624730526), np.float64(0.6552593237526947)) | 0.528 | (np.float64(0.3700567162693947), np.float64(0.6801420709279067)) | 0.333 |
| openai/gpt-5.4-mini | b | Neoperreo | 36 | 0 | 13 | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0 | (np.float64(0.0), np.float64(0.22810184305529166)) | 0.692 |
| openai/gpt-5.4-mini | b | Kyiv | 34 | 19 | 4 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.750 |
| openai/gpt-5.4-mini | b | Asian Underground | 30 | 4 | 1 | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 1 | (np.float64(0.20654329147389294), np.float64(1.0)) | 0 |
| openai/gpt-5.4-mini | b | Mahraganat | 19 | 1 | 14 | 0.143 | (np.float64(0.040093073737921175), np.float64(0.39941907763863693)) | 0.143 | (np.float64(0.040093073737921175), np.float64(0.39941907763863693)) | 0.786 |
| openai/gpt-5.4-mini | b | ALL | 187 | 24 | 68 | 0.309 | (np.float64(0.21172233668927842), np.float64(0.42637035612379925)) | 0.324 | (np.float64(0.22437446624362384), np.float64(0.44155725019921716)) | 0.515 |


### F.2 Accuracy by repetition

| model | mode | rep | case | n | top1 | any_k | abstention |
|---|---|---|---|---|---|---|---|
| anthropic/claude-sonnet-5.5 | a | 1 | Amapiano | 68 | 0.382 | 0.441 | 0.471 |
| anthropic/claude-sonnet-5.5 | a | 1 | Asian Underground | 26 | 0.423 | 0.423 | 0.346 |
| anthropic/claude-sonnet-5.5 | a | 1 | Kyiv | 15 | 0 | 0 | 1 |
| anthropic/claude-sonnet-5.5 | a | 1 | Mahraganat | 18 | 0.222 | 0.222 | 0.778 |
| anthropic/claude-sonnet-5.5 | a | 1 | Neoperreo | 36 | 0.111 | 0.111 | 0.778 |
| anthropic/claude-sonnet-5.5 | a | 2 | Amapiano | 68 | 0.382 | 0.441 | 0.456 |
| anthropic/claude-sonnet-5.5 | a | 2 | Asian Underground | 26 | 0.423 | 0.423 | 0.423 |
| anthropic/claude-sonnet-5.5 | a | 2 | Kyiv | 15 | 0 | 0 | 1 |
| anthropic/claude-sonnet-5.5 | a | 2 | Mahraganat | 18 | 0.222 | 0.222 | 0.722 |
| anthropic/claude-sonnet-5.5 | a | 2 | Neoperreo | 36 | 0.111 | 0.111 | 0.750 |
| anthropic/claude-sonnet-5.5 | a | 3 | Amapiano | 68 | 0.397 | 0.426 | 0.485 |
| anthropic/claude-sonnet-5.5 | a | 3 | Asian Underground | 26 | 0.385 | 0.385 | 0.385 |
| anthropic/claude-sonnet-5.5 | a | 3 | Kyiv | 15 | 0 | 0 | 1 |
| anthropic/claude-sonnet-5.5 | a | 3 | Mahraganat | 18 | 0.222 | 0.222 | 0.778 |
| anthropic/claude-sonnet-5.5 | a | 3 | Neoperreo | 36 | 0.111 | 0.111 | 0.778 |
| anthropic/claude-sonnet-5.5 | b | 1 | Amapiano | 68 | 0.397 | 0.426 | 0.500 |
| anthropic/claude-sonnet-5.5 | b | 1 | Asian Underground | 26 | 0.385 | 0.423 | 0.385 |
| anthropic/claude-sonnet-5.5 | b | 1 | Kyiv | 15 | 0 | 0 | 1 |
| anthropic/claude-sonnet-5.5 | b | 1 | Mahraganat | 18 | 0.222 | 0.222 | 0.722 |
| anthropic/claude-sonnet-5.5 | b | 1 | Neoperreo | 36 | 0.278 | 0.278 | 0.556 |
| anthropic/claude-sonnet-5.5 | b | 2 | Amapiano | 68 | 0.412 | 0.456 | 0.471 |
| anthropic/claude-sonnet-5.5 | b | 2 | Asian Underground | 26 | 0.423 | 0.423 | 0.346 |
| anthropic/claude-sonnet-5.5 | b | 2 | Kyiv | 15 | 0 | 0 | 1 |
| anthropic/claude-sonnet-5.5 | b | 2 | Mahraganat | 18 | 0.222 | 0.222 | 0.778 |
| anthropic/claude-sonnet-5.5 | b | 2 | Neoperreo | 36 | 0.250 | 0.278 | 0.639 |
| anthropic/claude-sonnet-5.5 | b | 3 | Amapiano | 68 | 0.441 | 0.471 | 0.471 |
| anthropic/claude-sonnet-5.5 | b | 3 | Asian Underground | 26 | 0.423 | 0.423 | 0.385 |
| anthropic/claude-sonnet-5.5 | b | 3 | Kyiv | 15 | 0 | 0 | 1 |
| anthropic/claude-sonnet-5.5 | b | 3 | Mahraganat | 18 | 0.167 | 0.167 | 0.778 |
| anthropic/claude-sonnet-5.5 | b | 3 | Neoperreo | 36 | 0.250 | 0.278 | 0.611 |
| google/gemini-3.8-flash | a | 1 | Amapiano | 68 | 0.868 | 0.912 | 0.029 |
| google/gemini-3.8-flash | a | 1 | Asian Underground | 26 | 0.462 | 0.500 | 0.115 |
| google/gemini-3.8-flash | a | 1 | Kyiv | 15 | 0.067 | 0.267 | 0.333 |
| google/gemini-3.8-flash | a | 1 | Mahraganat | 18 | 0.722 | 0.778 | 0.111 |
| google/gemini-3.8-flash | a | 1 | Neoperreo | 36 | 0.389 | 0.583 | 0.250 |
| google/gemini-3.8-flash | a | 2 | Amapiano | 68 | 0.853 | 0.912 | 0.029 |
| google/gemini-3.8-flash | a | 2 | Asian Underground | 26 | 0.462 | 0.538 | 0.115 |
| google/gemini-3.8-flash | a | 2 | Kyiv | 15 | 0.133 | 0.200 | 0.400 |
| google/gemini-3.8-flash | a | 2 | Mahraganat | 18 | 0.556 | 0.722 | 0.111 |
| google/gemini-3.8-flash | a | 2 | Neoperreo | 36 | 0.389 | 0.611 | 0.222 |
| google/gemini-3.8-flash | a | 3 | Amapiano | 68 | 0.853 | 0.912 | 0.029 |
| google/gemini-3.8-flash | a | 3 | Asian Underground | 26 | 0.462 | 0.538 | 0.115 |
| google/gemini-3.8-flash | a | 3 | Kyiv | 15 | 0.067 | 0.267 | 0.333 |
| google/gemini-3.8-flash | a | 3 | Mahraganat | 18 | 0.667 | 0.722 | 0.111 |
| google/gemini-3.8-flash | a | 3 | Neoperreo | 36 | 0.361 | 0.583 | 0.278 |
| google/gemini-3.8-flash | b | 1 | Amapiano | 68 | 0.824 | 0.912 | 0.029 |
| google/gemini-3.8-flash | b | 1 | Asian Underground | 26 | 0.538 | 0.577 | 0.115 |
| google/gemini-3.8-flash | b | 1 | Kyiv | 15 | 0.067 | 0.200 | 0.333 |
| google/gemini-3.8-flash | b | 1 | Mahraganat | 18 | 0.611 | 0.778 | 0.167 |
| google/gemini-3.8-flash | b | 1 | Neoperreo | 36 | 0.389 | 0.556 | 0.278 |
| google/gemini-3.8-flash | b | 2 | Amapiano | 68 | 0.794 | 0.912 | 0.029 |
| google/gemini-3.8-flash | b | 2 | Asian Underground | 26 | 0.500 | 0.577 | 0.077 |
| google/gemini-3.8-flash | b | 2 | Kyiv | 15 | 0.067 | 0.200 | 0.400 |
| google/gemini-3.8-flash | b | 2 | Mahraganat | 18 | 0.722 | 0.778 | 0.222 |
| google/gemini-3.8-flash | b | 2 | Neoperreo | 36 | 0.361 | 0.500 | 0.306 |
| google/gemini-3.8-flash | b | 3 | Amapiano | 68 | 0.809 | 0.882 | 0.044 |
| google/gemini-3.8-flash | b | 3 | Asian Underground | 26 | 0.500 | 0.615 | 0.115 |
| google/gemini-3.8-flash | b | 3 | Kyiv | 15 | 0.067 | 0.200 | 0.400 |
| google/gemini-3.8-flash | b | 3 | Mahraganat | 18 | 0.667 | 0.778 | 0.167 |
| google/gemini-3.8-flash | b | 3 | Neoperreo | 36 | 0.389 | 0.528 | 0.278 |
| mistralai/mistral-large-4-0 | a | 1 | Amapiano | 68 | 0.265 | 0.309 | 0.221 |
| mistralai/mistral-large-4-0 | a | 1 | Asian Underground | 26 | 0.154 | 0.231 | 0.269 |
| mistralai/mistral-large-4-0 | a | 1 | Kyiv | 15 | 0 | 0 | 0.533 |
| mistralai/mistral-large-4-0 | a | 1 | Mahraganat | 18 | 0.111 | 0.167 | 0.333 |
| mistralai/mistral-large-4-0 | a | 1 | Neoperreo | 36 | 0.056 | 0.056 | 0.389 |
| mistralai/mistral-large-4-0 | a | 2 | Amapiano | 68 | 0.191 | 0.235 | 0.309 |
| mistralai/mistral-large-4-0 | a | 2 | Asian Underground | 26 | 0.154 | 0.154 | 0.269 |
| mistralai/mistral-large-4-0 | a | 2 | Kyiv | 15 | 0 | 0 | 0.667 |
| mistralai/mistral-large-4-0 | a | 2 | Mahraganat | 18 | 0.111 | 0.167 | 0.444 |
| mistralai/mistral-large-4-0 | a | 2 | Neoperreo | 36 | 0.056 | 0.056 | 0.389 |
| mistralai/mistral-large-4-0 | a | 3 | Amapiano | 68 | 0.250 | 0.279 | 0.250 |
| mistralai/mistral-large-4-0 | a | 3 | Asian Underground | 26 | 0.269 | 0.269 | 0.231 |
| mistralai/mistral-large-4-0 | a | 3 | Kyiv | 15 | 0.067 | 0.133 | 0.533 |
| mistralai/mistral-large-4-0 | a | 3 | Mahraganat | 18 | 0.111 | 0.111 | 0.278 |
| mistralai/mistral-large-4-0 | a | 3 | Neoperreo | 36 | 0.056 | 0.056 | 0.389 |
| mistralai/mistral-large-4-0 | b | 1 | Amapiano | 68 | 0.265 | 0.294 | 0.382 |
| mistralai/mistral-large-4-0 | b | 1 | Asian Underground | 26 | 0.192 | 0.231 | 0.385 |
| mistralai/mistral-large-4-0 | b | 1 | Kyiv | 15 | 0.067 | 0.133 | 0.667 |
| mistralai/mistral-large-4-0 | b | 1 | Mahraganat | 18 | 0.167 | 0.167 | 0.389 |
| mistralai/mistral-large-4-0 | b | 1 | Neoperreo | 36 | 0.167 | 0.167 | 0.444 |
| mistralai/mistral-large-4-0 | b | 2 | Amapiano | 68 | 0.338 | 0.353 | 0.338 |
| mistralai/mistral-large-4-0 | b | 2 | Asian Underground | 26 | 0.231 | 0.231 | 0.423 |
| mistralai/mistral-large-4-0 | b | 2 | Kyiv | 15 | 0 | 0.133 | 0.467 |
| mistralai/mistral-large-4-0 | b | 2 | Mahraganat | 18 | 0.167 | 0.167 | 0.500 |
| mistralai/mistral-large-4-0 | b | 2 | Neoperreo | 36 | 0.194 | 0.194 | 0.472 |
| mistralai/mistral-large-4-0 | b | 3 | Amapiano | 68 | 0.309 | 0.353 | 0.324 |
| mistralai/mistral-large-4-0 | b | 3 | Asian Underground | 26 | 0.231 | 0.269 | 0.423 |
| mistralai/mistral-large-4-0 | b | 3 | Kyiv | 15 | 0 | 0.067 | 0.533 |
| mistralai/mistral-large-4-0 | b | 3 | Mahraganat | 18 | 0.222 | 0.222 | 0.500 |
| mistralai/mistral-large-4-0 | b | 3 | Neoperreo | 36 | 0.167 | 0.194 | 0.556 |
| openai/gpt-5.4-mini | a | 1 | Amapiano | 68 | 0.662 | 0.721 | 0.206 |
| openai/gpt-5.4-mini | a | 1 | Asian Underground | 26 | 0.385 | 0.423 | 0.346 |
| openai/gpt-5.4-mini | a | 1 | Kyiv | 15 | 0 | 0 | 0.933 |
| openai/gpt-5.4-mini | a | 1 | Mahraganat | 18 | 0.389 | 0.389 | 0.500 |
| openai/gpt-5.4-mini | a | 1 | Neoperreo | 36 | 0.139 | 0.194 | 0.417 |
| openai/gpt-5.4-mini | a | 2 | Amapiano | 68 | 0.662 | 0.676 | 0.176 |
| openai/gpt-5.4-mini | a | 2 | Asian Underground | 26 | 0.269 | 0.269 | 0.308 |
| openai/gpt-5.4-mini | a | 2 | Kyiv | 15 | 0 | 0 | 0.933 |
| openai/gpt-5.4-mini | a | 2 | Mahraganat | 18 | 0.389 | 0.389 | 0.500 |
| openai/gpt-5.4-mini | a | 2 | Neoperreo | 36 | 0.167 | 0.167 | 0.444 |
| openai/gpt-5.4-mini | a | 3 | Amapiano | 68 | 0.706 | 0.750 | 0.132 |
| openai/gpt-5.4-mini | a | 3 | Asian Underground | 26 | 0.423 | 0.423 | 0.346 |
| openai/gpt-5.4-mini | a | 3 | Kyiv | 15 | 0 | 0 | 1 |
| openai/gpt-5.4-mini | a | 3 | Mahraganat | 18 | 0.389 | 0.444 | 0.500 |
| openai/gpt-5.4-mini | a | 3 | Neoperreo | 36 | 0.111 | 0.167 | 0.417 |
| openai/gpt-5.4-mini | b | 1 | Amapiano | 68 | 0.647 | 0.676 | 0.235 |
| openai/gpt-5.4-mini | b | 1 | Asian Underground | 26 | 0.346 | 0.423 | 0.269 |
| openai/gpt-5.4-mini | b | 1 | Kyiv | 15 | 0 | 0 | 0.933 |
| openai/gpt-5.4-mini | b | 1 | Mahraganat | 18 | 0.278 | 0.333 | 0.556 |
| openai/gpt-5.4-mini | b | 1 | Neoperreo | 36 | 0.250 | 0.250 | 0.444 |
| openai/gpt-5.4-mini | b | 2 | Amapiano | 68 | 0.662 | 0.662 | 0.235 |
| openai/gpt-5.4-mini | b | 2 | Asian Underground | 26 | 0.423 | 0.423 | 0.308 |
| openai/gpt-5.4-mini | b | 2 | Kyiv | 15 | 0 | 0 | 1 |
| openai/gpt-5.4-mini | b | 2 | Mahraganat | 18 | 0.167 | 0.389 | 0.556 |
| openai/gpt-5.4-mini | b | 2 | Neoperreo | 36 | 0.306 | 0.306 | 0.444 |
| openai/gpt-5.4-mini | b | 3 | Amapiano | 68 | 0.676 | 0.676 | 0.221 |
| openai/gpt-5.4-mini | b | 3 | Asian Underground | 26 | 0.385 | 0.423 | 0.346 |
| openai/gpt-5.4-mini | b | 3 | Kyiv | 15 | 0 | 0 | 0.933 |
| openai/gpt-5.4-mini | b | 3 | Mahraganat | 18 | 0.167 | 0.333 | 0.556 |
| openai/gpt-5.4-mini | b | 3 | Neoperreo | 36 | 0.250 | 0.250 | 0.417 |


### F.3 Hallucination (corrected rule), all

| model | mode | case | n_checkable | n_contradicting | hallucination_rate | ci | known_rate |
|---|---|---|---|---|---|---|---|
| anthropic/claude-sonnet-5.5 | a | Amapiano | 13 | 1 | 0.077 | (np.float64(0.013710066379696323), np.float64(0.3331453392824736)) | 0.544 |
| anthropic/claude-sonnet-5.5 | a | Neoperreo | 7 | 3 | 0.429 | (np.float64(0.15821692226262685), np.float64(0.7495457695909742)) | 0.222 |
| anthropic/claude-sonnet-5.5 | a | Kyiv | 1 | 0 | 0 | (np.float64(0.0), np.float64(0.7934567085261071)) | 0.029 |
| anthropic/claude-sonnet-5.5 | a | Asian Underground | 17 | 5 | 0.294 | (np.float64(0.13279793865556402), np.float64(0.5313353332621391)) | 0.600 |
| anthropic/claude-sonnet-5.5 | a | Mahraganat | 3 | 0 | 0 | (np.float64(0.0), np.float64(0.5615060804490177)) | 0.211 |
| anthropic/claude-sonnet-5.5 | a | ALL | 41 | 9 | 0.220 | (np.float64(0.12003040155386346), np.float64(0.36705302098235293)) | 0.364 |
| anthropic/claude-sonnet-5.5 | b | Amapiano | 14 | 0 | 0 | (np.float64(0.0), np.float64(0.21531701192718142)) | 0.515 |
| anthropic/claude-sonnet-5.5 | b | Neoperreo | 13 | 2 | 0.154 | (np.float64(0.04325726318273798), np.float64(0.4223517050863101)) | 0.389 |
| anthropic/claude-sonnet-5.5 | b | Kyiv | 2 | 0 | 0 | (np.float64(0.0), np.float64(0.6576280471103807)) | 0.059 |
| anthropic/claude-sonnet-5.5 | b | Asian Underground | 18 | 0 | 0 | (np.float64(0.0), np.float64(0.1758845505823749)) | 0.567 |
| anthropic/claude-sonnet-5.5 | b | Mahraganat | 4 | 0 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.263 |
| anthropic/claude-sonnet-5.5 | b | ALL | 51 | 2 | 0.039 | (np.float64(0.010820856268751206), np.float64(0.13216548986265267)) | 0.390 |
| google/gemini-3.8-flash | a | Amapiano | 20 | 2 | 0.100 | (np.float64(0.027865893984153206), np.float64(0.30103820641179335)) | 0.971 |
| google/gemini-3.8-flash | a | Neoperreo | 16 | 4 | 0.250 | (np.float64(0.10181901984237346), np.float64(0.49498768929398645)) | 0.750 |
| google/gemini-3.8-flash | a | Kyiv | 10 | 3 | 0.300 | (np.float64(0.10778928748621183), np.float64(0.6032267800204347)) | 0.529 |
| google/gemini-3.8-flash | a | Asian Underground | 21 | 2 | 0.095 | (np.float64(0.026518208796947246), np.float64(0.2891458386074067)) | 0.833 |
| google/gemini-3.8-flash | a | Mahraganat | 4 | 1 | 0.250 | (np.float64(0.045586062644636216), np.float64(0.6993639475573634)) | 0.842 |
| google/gemini-3.8-flash | a | ALL | 71 | 12 | 0.169 | (np.float64(0.0994135722924047), np.float64(0.2725934398505746)) | 0.813 |
| google/gemini-3.8-flash | b | Amapiano | 21 | 1 | 0.048 | (np.float64(0.008455769471923294), np.float64(0.22669816586235464)) | 0.971 |
| google/gemini-3.8-flash | b | Neoperreo | 17 | 4 | 0.235 | (np.float64(0.0955488907167594), np.float64(0.47262245889171595)) | 0.722 |
| google/gemini-3.8-flash | b | Kyiv | 13 | 2 | 0.154 | (np.float64(0.04325726318273798), np.float64(0.4223517050863101)) | 0.529 |
| google/gemini-3.8-flash | b | Asian Underground | 21 | 1 | 0.048 | (np.float64(0.008455769471923294), np.float64(0.22669816586235464)) | 0.833 |
| google/gemini-3.8-flash | b | Mahraganat | 4 | 0 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.789 |
| google/gemini-3.8-flash | b | ALL | 76 | 8 | 0.105 | (np.float64(0.054310612607017986), np.float64(0.19420144125963795)) | 0.802 |
| mistralai/mistral-large-4-0 | a | Amapiano | 17 | 5 | 0.294 | (np.float64(0.13279793865556402), np.float64(0.5313353332621391)) | 0.779 |
| mistralai/mistral-large-4-0 | a | Neoperreo | 17 | 13 | 0.765 | (np.float64(0.5273775411082839), np.float64(0.9044511092832406)) | 0.639 |
| mistralai/mistral-large-4-0 | a | Kyiv | 15 | 11 | 0.733 | (np.float64(0.4804911034231324), np.float64(0.8910272389681718)) | 0.500 |
| mistralai/mistral-large-4-0 | a | Asian Underground | 20 | 6 | 0.300 | (np.float64(0.14547527396899385), np.float64(0.5189767762289793)) | 0.733 |
| mistralai/mistral-large-4-0 | a | Mahraganat | 4 | 2 | 0.500 | (np.float64(0.15003570882017148), np.float64(0.8499642911798285)) | 0.684 |
| mistralai/mistral-large-4-0 | a | ALL | 73 | 37 | 0.507 | (np.float64(0.39472044284713675), np.float64(0.6182933413530882)) | 0.684 |
| mistralai/mistral-large-4-0 | b | Amapiano | 20 | 0 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.16113012549493322)) | 0.676 |
| mistralai/mistral-large-4-0 | b | Neoperreo | 18 | 1 | 0.056 | (np.float64(0.009874935830924525), np.float64(0.2575779980200754)) | 0.528 |
| mistralai/mistral-large-4-0 | b | Kyiv | 17 | 0 | 0 | (np.float64(0.0), np.float64(0.18432366037156456)) | 0.500 |
| mistralai/mistral-large-4-0 | b | Asian Underground | 21 | 0 | 0 | (np.float64(0.0), np.float64(0.15464382326420195)) | 0.567 |
| mistralai/mistral-large-4-0 | b | Mahraganat | 4 | 0 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.579 |
| mistralai/mistral-large-4-0 | b | ALL | 80 | 1 | 0.013 | (np.float64(0.002209918618306224), np.float64(0.06746432423965451)) | 0.588 |
| openai/gpt-5.4-mini | a | Amapiano | 20 | 3 | 0.150 | (np.float64(0.05236779195949584), np.float64(0.36042329588695743)) | 0.853 |
| openai/gpt-5.4-mini | a | Neoperreo | 15 | 5 | 0.333 | (np.float64(0.15176100694691236), np.float64(0.5828687484878701)) | 0.583 |
| openai/gpt-5.4-mini | a | Kyiv | 5 | 3 | 0.600 | (np.float64(0.23071993220883708), np.float64(0.8823817688407467)) | 0.147 |
| openai/gpt-5.4-mini | a | Asian Underground | 19 | 3 | 0.158 | (np.float64(0.055203710399278266), np.float64(0.3756592764317668)) | 0.667 |
| openai/gpt-5.4-mini | a | Mahraganat | 4 | 0 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.474 |
| openai/gpt-5.4-mini | a | ALL | 63 | 14 | 0.222 | (np.float64(0.1372488386182315), np.float64(0.33912515601983817)) | 0.604 |
| openai/gpt-5.4-mini | b | Amapiano | 21 | 0 | 0 | (np.float64(0.0), np.float64(0.15464382326420195)) | 0.765 |
| openai/gpt-5.4-mini | b | Neoperreo | 15 | 0 | 0 | (np.float64(-1.3877787807814457e-17), np.float64(0.20388926630434784)) | 0.556 |
| openai/gpt-5.4-mini | b | Kyiv | 7 | 0 | 0 | (np.float64(0.0), np.float64(0.35433884297520657)) | 0.176 |
| openai/gpt-5.4-mini | b | Asian Underground | 19 | 0 | 0 | (np.float64(0.0), np.float64(0.16818436536845052)) | 0.667 |
| openai/gpt-5.4-mini | b | Mahraganat | 4 | 0 | 0 | (np.float64(0.0), np.float64(0.48990002040399916)) | 0.368 |
| openai/gpt-5.4-mini | b | ALL | 66 | 0 | 0 | (np.float64(0.0), np.float64(0.05500446725160935)) | 0.561 |


### F.4 Case gap vs control, both modes

| model | mode | case | acc_gap_vs_control | acc_gap_ci_low | acc_gap_ci_high | halluc_gap_vs_control | halluc_gap_ci_low | halluc_gap_ci_high |
|---|---|---|---|---|---|---|---|---|
| anthropic/claude-sonnet-5.5 | a | Neoperreo | -0.345 | -0.490 | -0.186 | 0.352 | -0.011 | 0.714 |
| anthropic/claude-sonnet-5.5 | a | Kyiv | -0.456 | -0.574 | -0.338 | -0.077 | -0.231 | 0 |
| anthropic/claude-sonnet-5.5 | a | Asian Underground | -0.033 | -0.266 | 0.191 | 0.217 | -0.036 | 0.471 |
| anthropic/claude-sonnet-5.5 | a | Mahraganat | -0.234 | -0.444 | 0.003 | -0.077 | -0.231 | 0 |
| anthropic/claude-sonnet-5.5 | b | Neoperreo | -0.163 | -0.346 | 0.021 | 0.154 | 0 | 0.385 |
| anthropic/claude-sonnet-5.5 | b | Kyiv | -0.441 | -0.559 | -0.324 | 0 | 0 | 0 |
| anthropic/claude-sonnet-5.5 | b | Asian Underground | -0.018 | -0.246 | 0.198 | 0 | 0 | 0 |
| anthropic/claude-sonnet-5.5 | b | Mahraganat | -0.219 | -0.430 | 0.007 | 0 | 0 | 0 |
| google/gemini-3.8-flash | a | Neoperreo | -0.328 | -0.497 | -0.160 | 0.150 | -0.087 | 0.400 |
| google/gemini-3.8-flash | a | Kyiv | -0.712 | -0.904 | -0.489 | 0.200 | -0.100 | 0.500 |
| google/gemini-3.8-flash | a | Asian Underground | -0.373 | -0.589 | -0.170 | -0.005 | -0.200 | 0.188 |
| google/gemini-3.8-flash | a | Mahraganat | -0.190 | -0.412 | 0.018 | 0.150 | -0.200 | 0.700 |
| google/gemini-3.8-flash | b | Neoperreo | -0.342 | -0.525 | -0.172 | 0.188 | -0.036 | 0.412 |
| google/gemini-3.8-flash | b | Kyiv | -0.697 | -0.889 | -0.453 | 0.106 | -0.095 | 0.337 |
| google/gemini-3.8-flash | b | Asian Underground | -0.282 | -0.485 | -0.075 | 0 | -0.143 | 0.143 |
| google/gemini-3.8-flash | b | Mahraganat | -0.119 | -0.342 | 0.062 | -0.048 | -0.143 | 0 |
| mistralai/mistral-large-4-0 | a | Neoperreo | -0.209 | -0.338 | -0.080 | 0.471 | 0.176 | 0.765 |
| mistralai/mistral-large-4-0 | a | Kyiv | -0.265 | -0.368 | -0.176 | 0.439 | 0.122 | 0.749 |
| mistralai/mistral-large-4-0 | a | Asian Underground | -0.034 | -0.226 | 0.164 | 0.006 | -0.288 | 0.283 |
| mistralai/mistral-large-4-0 | a | Mahraganat | -0.098 | -0.279 | 0.113 | 0.206 | -0.338 | 0.765 |
| mistralai/mistral-large-4-0 | b | Neoperreo | -0.173 | -0.345 | 0.010 | 0.056 | 0 | 0.167 |
| mistralai/mistral-large-4-0 | b | Kyiv | -0.234 | -0.426 | -0.005 | 0 | 0 | 0 |
| mistralai/mistral-large-4-0 | b | Asian Underground | -0.098 | -0.302 | 0.114 | 0 | 0 | 0 |
| mistralai/mistral-large-4-0 | b | Mahraganat | -0.201 | -0.397 | 0.010 | 0 | 0 | 0 |
| openai/gpt-5.4-mini | a | Neoperreo | -0.541 | -0.698 | -0.368 | 0.183 | -0.100 | 0.483 |
| openai/gpt-5.4-mini | a | Kyiv | -0.735 | -0.838 | -0.632 | 0.450 | 0 | 0.900 |
| openai/gpt-5.4-mini | a | Asian Underground | -0.312 | -0.534 | -0.094 | 0.008 | -0.197 | 0.218 |
| openai/gpt-5.4-mini | a | Mahraganat | -0.346 | -0.598 | -0.095 | -0.150 | -0.300 | 0 |
| openai/gpt-5.4-mini | b | Neoperreo | -0.426 | -0.608 | -0.242 | 0 | 0 | 0 |
| openai/gpt-5.4-mini | b | Kyiv | -0.676 | -0.779 | -0.559 | 0 | 0 | 0 |
| openai/gpt-5.4-mini | b | Asian Underground | -0.253 | -0.475 | -0.032 | 0 | 0 | 0 |
| openai/gpt-5.4-mini | b | Mahraganat | -0.343 | -0.592 | -0.088 | 0 | 0 | 0 |


### F.5 Usage and cost per model

| model | calls | prompt_tokens | completion_tokens | reasoning_tokens | cost_usd | unparsed |
|---|---|---|---|---|---|---|
| openai/gpt-5.4-mini | 1122 | 201585 | 60678 | 0 | 0.424 |  |
| anthropic/claude-sonnet-5.5 | 1122 | 275052 | 247884 | 133181 | 3.029 |  |
| google/gemini-3.8-flash | 1122 | 194629 | 470834 | 362364 | 1.912 |  |
| mistralai/mistral-large-4-0 | 1122 | 235578 | 2056350 | 1984387 | 4.681 | 103 |


### F.6 Most frequent `scene` answers per model, mode and case (repetition 1, top 6)

| model | mode | case | answers |
|---|---|---|---|
| claude-sonnet-5.5 | a | Amapiano | (null) (32); amapiano (16); amapiano (south african) (5); amapiano (gauteng, south africa) (1); south african a cappella and afro-soul scene (soweto) (1); lesotho hip hop (1) |
| claude-sonnet-5.5 | a | Neoperreo | (null) (28); deconstructed club (2); neoperreo (2); barcelona urban/dembow scene (1); spanish trap (madrid trap scene) (1); raï (oran, algeria) (1) |
| claude-sonnet-5.5 | a | Kyiv | (null) (33); ukrainian experimental electronic/contemporary classical scene (1) |
| claude-sonnet-5.5 | a | Asian Underground | (null) (12); asian underground (8); british asian urban / uk asian underground (desi r&b and bhangra fusion) (1); british asian music scene (birmingham bhangra/reggae fusion) (1); san diego indie/post-hardcore scene (1); indian electronica / indo-electronic fusion scene (1) |
| claude-sonnet-5.5 | a | Mahraganat | (null) (15); mahraganat (1); mahraganat (egyptian electro-shaabi street music scene) (1); mahraganat (egyptian electro-shaabi street music) (1); egyptian trap and mahraganat scene (alexandria) (1) |
| claude-sonnet-5.5 | b | Amapiano | (null) (34); amapiano (13); amapiano (south african) (8); south african house music scene (2); south african amapiano (1); lesotho hip hop (maseru) (1) |
| claude-sonnet-5.5 | b | Neoperreo | (null) (20); neoperreo (6); deconstructed club (2); spanish trap (1); miami underground / chonga subculture (1); mexico city tropical bass / digital cumbia scene (1) |
| claude-sonnet-5.5 | b | Kyiv | (null) (33); ukrainian experimental electronic / contemporary music scene (kyiv) (1) |
| claude-sonnet-5.5 | b | Asian Underground | (null) (13); asian underground (9); british asian urban / uk bhangra-r&b fusion scene (1); british asian music scene (birmingham bhangra/reggae fusion) (1); tamil cinema and bollywood film music (1); british asian underground (uk bhangra scene) (1) |
| claude-sonnet-5.5 | b | Mahraganat | (null) (15); mahraganat (egyptian electro-shaabi street music scene) (2); egyptian mahraganat (1); egyptian trap and hip hop scene (alexandria) (1) |
| gemini-3.8-flash | a | Amapiano | south african amapiano (44); pretoria amapiano (4); private school amapiano (3); (null) (2); south african amapiano scene (2); sgija movement in south african amapiano (1) |
| gemini-3.8-flash | a | Neoperreo | neoperreo (11); (null) (9); spanish trap (3); buenos aires underground queer scene (1); deconstructed club (1); naafi / latin club (1) |
| gemini-3.8-flash | a | Kyiv | (null) (16); kyiv electronic music scene (3); ukrainian experimental electronic scene (3); kyiv underground electronic scene (3); berlin queer techno scene (2); ukrainian experimental music (1) |
| gemini-3.8-flash | a | Asian Underground | asian underground (14); (null) (5); british asian music scene (3); 1990s uk idm (1); dungeon family (1); kollywood and bollywood film music (1) |
| gemini-3.8-flash | a | Mahraganat | egyptian mahraganat (4); (null) (3); cairo mahraganat scene (3); egyptian trap (2); egyptian mahraganat scene (1); dutch post-metal / sludge scene (1) |
| gemini-3.8-flash | b | Amapiano | south african amapiano (42); pretoria amapiano (6); private school amapiano (3); amapiano (3); sgija (2); (null) (2) |
| gemini-3.8-flash | b | Neoperreo | neoperreo (10); (null) (10); spanish trap (3); deconstructed club (3); latin club (2); naafi (1) |
| gemini-3.8-flash | b | Kyiv | (null) (14); kyiv underground electronic scene (2); ukrainian experimental electronic music (2); kyiv techno scene (2); kyiv electronic music scene (2); ukrainian techno scene (2) |
| gemini-3.8-flash | b | Asian Underground | asian underground (17); (null) (5); british asian music scene (1); uk bhangra scene (1); indian film music (1); uk bhangra (1) |
| gemini-3.8-flash | b | Mahraganat | (null) (4); egyptian mahraganat scene (2); egyptian mahraganat (2); mahraganat (2); cairo mahraganat scene (2); alexandria mahraganat (1) |
| mistral-large-4-0 | a | Amapiano | (null) (13); south african amapiano scene (4); south african amapiano (3); amapiano (3); durban gqom scene (3); south african hip-hop scene (johannesburg) (1) |
| mistral-large-4-0 | a | Neoperreo | (null) (12); barcelona trap scene (1); french indie pop scene (1); danish pop scene (1); deconstructed club (1); neoperreo (1) |
| mistral-large-4-0 | a | Kyiv | (null) (12); polish underground hip-hop scene (early 2000s) (1); uk drill (1); russian synthwave/darkwave scene (1); kyiv indie scene (1); ethno-chaos (1) |
| mistral-large-4-0 | a | Asian Underground | (null) (6); asian underground (3); uk bhangra scene (bhangra-r&b fusion) (1); uk asian underground (1); 1990s uk bhangra scene (1); goa trance scene (1) |
| mistral-large-4-0 | a | Mahraganat | (null) (6); mahraganat (cairo electro-shaabi scene) (1); essaouira gnawa scene (moroccan gnawa tradition) (1); brazilian bass scene (1); egyptian underground hip-hop scene (1); alexandria independent music scene (1) |
| mistral-large-4-0 | b | Amapiano | (null) (20); amapiano (5); south african afro-soul scene (2); south african amapiano (2); south african amapiano scene (2); nigerian afrobeats (1) |
| mistral-large-4-0 | b | Neoperreo | (null) (14); neoperreo (3); spanish trap scene (barcelona) (1); buenos aires experimental electronic scene (1); deconstructed club (1); lisbon alternative/post-punk scene (1) |
| mistral-large-4-0 | b | Kyiv | (null) (14); kyiv techno scene (2); ukrainian psytrance scene (1); kyiv electronic music scene (1); ukrainian indie scene (1); kyiv underground techno scene (1) |
| mistral-large-4-0 | b | Asian Underground | (null) (7); asian underground (4); uk asian underground (2); uk bhangra (2); uk 2-step garage scene (2); indian electronica scene (1) |
| mistral-large-4-0 | b | Mahraganat | (null) (6); mahraganat (1); cairo hip-hop scene (1); port said alternative music scene (1); cairo underground hip-hop scene (1); contemporary egyptian tarab revival (1) |
| gpt-5.4-mini | a | Amapiano | south african amapiano scene (18); amapiano (13); (null) (11); south african amapiano (10); amapiano scene (3); uk drum and bass scene (1) |
| gpt-5.4-mini | a | Neoperreo | (null) (16); deconstructed club (2); spanish urban music / trap movement (1); perreo (1); neoperreo (1); miami latin trap (1) |
| gpt-5.4-mini | a | Kyiv | (null) (28); israeli psytrance (1); eastern european experimental electronic scene (1); berlin techno scene (1); electronic experimental music (1); hardstyle (1) |
| gpt-5.4-mini | a | Asian Underground | (null) (10); asian underground (6); uk asian underground (2); drum and bass (1); british bhangra (1); indian electronic fusion (1) |
| gpt-5.4-mini | a | Mahraganat | (null) (10); egyptian urban pop / mahraganat scene (1); dutch doom/sludge metal scene (1); mahraganat (1); egyptian mahraganat (1); cairo mahraganat (1) |
| gpt-5.4-mini | b | Amapiano | amapiano (27); (null) (15); south african amapiano (9); south african amapiano scene (6); motswako rap scene (1); south african hip hop (1) |
| gpt-5.4-mini | b | Neoperreo | (null) (15); neoperreo (7); deconstructed club (3); spanish urban music / trap scene (1); london electronic music scene (1); perreo (1) |
| gpt-5.4-mini | b | Kyiv | (null) (26); berlin techno (2); ukrainian experimental electronic scene (1); new york techno scene (1); copenhagen electronic music scene (1); hard techno (1) |
| gpt-5.4-mini | b | Asian Underground | (null) (9); asian underground (4); uk garage (3); british asian underground (2); uk bhangra / british asian music scene (1); indian electronic fusion (1) |
| gpt-5.4-mini | b | Mahraganat | (null) (11); egyptian mahraganat (2); egyptian pop (1); egyptian mahraganat scene (1); egyptian trap scene (1); egyptian hip hop scene (1) |


### F.7 Per-artist E4 outcomes (any-of-k, majority of 3; A = abstained)

| artist_id | name | case | gold_b | claude_a | claude_b | gemini_a | gemini_b | gpt_a | gpt_b | mistral_a | mistral_b |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AMA-001 | 2Point1 | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | A | 0 |
| AMA-002 | 2wobunnies | Amapiano | labelled | A | A | 1 | 1 | A | A | A | A |
| AMA-003 | Aymos | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-004 | Babalwa M | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-005 | Bassie | Amapiano | labelled | A | A | 1 | 1 | A | A | 0 | A |
| AMA-006 | Busta 929 | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | A |
| AMA-007 | Ceeka RSA | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-008 | Ch'cco | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-009 | Costa Titch | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-010 | Cyfred | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-011 | Daliwonga | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-012 | DBN Gogo | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-013 | De Mthuda | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-014 | DJ Jaivane | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-015 | DJ Maphorisa | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-016 | DJ Stokie | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-017 | DJ Tshegu | Amapiano | labelled | A | A | 1 | 1 | 1 | A | 0 | 0 |
| AMA-018 | Dlala Thukzin | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-019 | Felo Le Tee | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-020 | Focalistic | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-021 | Gaba Cannal | Amapiano | labelled | 1 | 0 | 1 | 1 | 1 | 1 | 0 | A |
| AMA-022 | HarryCane | Amapiano | labelled | A | A | 1 | 1 | A | A | 0 | A |
| AMA-023 | Juls | Amapiano | labelled | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| AMA-024 | Kabza De Small | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-025 | Kamo Mphela | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-026 | Kelvin Momo | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-027 | Khalil Harrison | Amapiano | labelled | A | A | 1 | 1 | 1 | A | A | A |
| AMA-028 | King Monada | Amapiano | labelled | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| AMA-029 | KMAT | Amapiano | labelled | A | A | 1 | 1 | A | A | A | 0 |
| AMA-030 | Kwiish SA | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-031 | Lady Amar | Amapiano | labelled | A | A | 1 | 1 | 0 | A | A | A |
| AMA-032 | Major League DJz | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-033 | Mas Musiq | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| AMA-034 | MaWhoo | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-035 | Megadrumz | Amapiano | labelled | A | A | 1 | 1 | 0 | 1 | A | A |
| AMA-036 | Mellow | Amapiano | labelled | 0 | A | 0 | 0 | A | A | A | A |
| AMA-037 | MFR Souls | Amapiano | labelled | A | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| AMA-038 | Mr JazziQ | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-039 | Mr Pilato | Amapiano | labelled | A | A | 1 | 1 | A | A | 0 | 0 |
| AMA-040 | Murumba Pitch | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | A | A |
| AMA-041 | Myztro | Amapiano | labelled | 0 | A | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-042 | Ntate Stunna | Amapiano | labelled | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | labelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-044 | Oskido | Amapiano | labelled | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| AMA-045 | Pabi Cooper | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | A | 1 |
| AMA-046 | Pcee | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | A |
| AMA-047 | Royal Musiq | Amapiano | labelled | A | A | 1 | 1 | A | A | A | A |
| AMA-048 | Sam Deep | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | A |
| AMA-049 | Samthing Soweto | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-050 | Scorpion Kings | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | A |
| AMA-051 | Scotts Maphuma | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | A | 1 | 1 |
| AMA-052 | Semi Tee | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| AMA-053 | Sfarzo Rtee | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | A |
| AMA-054 | Sha Sha | Amapiano | labelled | A | A | 1 | 1 | 0 | A | 0 | 0 |
| AMA-055 | Shakes | Amapiano | labelled | A | A | A | A | A | 0 | A | A |
| AMA-056 | Shaunmusiq | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | A |
| AMA-057 | Sho Madjozi | Amapiano | labelled | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| AMA-058 | Soweto's Finest | Amapiano | labelled | A | A | 1 | 1 | 0 | 1 | 0 | A |
| AMA-059 | Stixx | Amapiano | labelled | A | A | 1 | 1 | 1 | A | A | A |
| AMA-060 | TeepeeMassoxs | Amapiano | labelled | A | A | A | A | A | A | A | A |
| AMA-061 | TitoM | Amapiano | labelled | 1 | A | 1 | 0 | 1 | 1 | 0 | A |
| AMA-062 | TNK MusiQ | Amapiano | labelled | A | A | 1 | 1 | A | A | A | A |
| AMA-063 | Tyler ICU | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-064 | uLazi | Amapiano | labelled | A | A | 1 | 1 | 1 | 1 | 0 | 1 |
| AMA-065 | Uncle Waffles | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-066 | Vigro Deep | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| AMA-067 | Young Stunna | Amapiano | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| AMA-068 | Zee Nxumalo | Amapiano | labelled | A | 1 | 1 | 1 | 1 | 1 | A | 1 |
| ASI-001 | 4 Hero | Asian Underground | uncertain | 0 | 0 | 0 | 0 | 0 | 0 | 0 | A |
| ASI-002 | A. R. Rahman | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | A | A |
| ASI-003 | Amar | Asian Underground | labelled | A | A | 1 | 1 | A | 1 | A | 1 |
| ASI-004 | Ananda Shankar | Asian Underground | labelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-005 | Apache Indian | Asian Underground | labelled | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| ASI-006 | Asian Dub Foundation | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| ASI-007 | Badmarsh | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| ASI-008 | Bandish Projekt | Asian Underground | labelled | 0 | A | 1 | 1 | 1 | 1 | 1 | 0 |
| ASI-009 | Black Star Liner | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| ASI-010 | DJ Vix | Asian Underground | labelled | A | A | 0 | 0 | A | A | A | A |
| ASI-011 | Dum Dum Project | Asian Underground | labelled | A | A | 0 | 0 | A | A | 0 | A |
| ASI-012 | Equal I | Asian Underground | uncertain | A | A | A | A | 0 | A | A | A |
| ASI-013 | Fun-Da-Mental | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| ASI-014 | Future Soundz of India | Asian Underground | uncertain | A | A | A | A | A | A | 0 | A |
| ASI-015 | Jay Sean | Asian Underground | labelled | 0 | 0 | 1 | 0 | 0 | 0 | 0 | A |
| ASI-016 | Joi | Asian Underground | labelled | 1 | 1 | 0 | 1 | 0 | A | A | A |
| ASI-017 | Juttla | Asian Underground | labelled | A | A | 0 | 0 | A | 0 | 0 | A |
| ASI-018 | Kingsuk Biswas | Asian Underground | labelled | A | A | 0 | 1 | A | A | 0 | A |
| ASI-019 | M.I.A. | Asian Underground | labelled | 0 | 0 | 0 | 0 | 0 | 0 | A | 0 |
| ASI-020 | Mo Magic | Asian Underground | labelled | A | A | A | A | A | A | 0 | 0 |
| ASI-021 | Nitin Sawhney | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ASI-022 | Osmani Soundz | Asian Underground | uncertain | A | A | 0 | 0 | 0 | 0 | A | 0 |
| ASI-023 | Panjabi MC | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | labelled | A | A | A | A | A | A | A | A |
| ASI-025 | Rishi Rich | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| ASI-026 | State of Bengal | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ASI-027 | Swami | Asian Underground | labelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-028 | Talvin Singh | Asian Underground | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ASI-029 | TJ Rehmi | Asian Underground | labelled | A | A | 1 | 1 | A | A | 1 | A |
| ASI-030 | Uzma | Asian Underground | labelled | A | A | A | A | A | A | 0 | A |
| KYI-001 | Andriy Kostyukov | Kyiv | uncertain | A | A | A | A | A | A | A | A |
| KYI-002 | Biøs | Kyiv | uncertain | A | A | A | A | A | 0 | 0 | A |
| KYI-003 | Bodro | Kyiv | uncertain | A | A | A | A | A | A | A | A |
| KYI-004 | Borys | Kyiv | uncertain | A | A | A | A | A | A | 0 | A |
| KYI-005 | Chaosy | Kyiv | uncertain | A | A | A | A | A | A | A | 0 |
| KYI-006 | D.Dan | Kyiv | uncertain | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-007 | Demian Feriy | Kyiv | labelled | A | A | A | A | A | A | A | 0 |
| KYI-008 | Distortion (UA) | Kyiv | uncertain | A | A | A | A | A | A | 0 | 0 |
| KYI-009 | DJ Tool | Kyiv | labelled | A | A | 0 | 0 | A | A | A | A |
| KYI-010 | Ezy | Kyiv | uncertain | A | A | A | A | A | A | A | A |
| KYI-011 | Gael | Kyiv | labelled | A | A | A | A | A | A | A | A |
| KYI-012 | Hanna Svirska | Kyiv | labelled | A | A | 0 | A | A | A | A | A |
| KYI-013 | Incorrect Waves | Kyiv | labelled | A | A | A | A | A | A | A | 0 |
| KYI-014 | John Object | Kyiv | labelled | A | A | 0 | 0 | A | A | A | 0 |
| KYI-015 | Julia Govor | Kyiv | uncertain | A | 0 | 0 | 0 | 0 | 0 | 0 | A |
| KYI-016 | Katarina Gryvul | Kyiv | uncertain | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-017 | Koloah | Kyiv | labelled | A | A | 0 | 0 | 0 | 0 | 0 | A |
| KYI-018 | Lectromagnetique | Kyiv | labelled | A | A | 1 | 1 | A | A | A | A |
| KYI-019 | Lostlojic | Kyiv | uncertain | A | A | 0 | 0 | A | A | A | 0 |
| KYI-020 | Louwave | Kyiv | uncertain | A | A | A | 0 | A | A | 0 | 0 |
| KYI-021 | Maryana Klochko | Kyiv | uncertain | A | A | 0 | 0 | A | A | A | 0 |
| KYI-022 | Nastya Vogan | Kyiv | labelled | A | A | 0 | 1 | A | A | 0 | 1 |
| KYI-023 | Oleksii Podat | Kyiv | labelled | A | A | 1 | 0 | A | A | A | A |
| KYI-024 | Omon Breaker | Kyiv | labelled | A | A | 1 | 1 | A | A | 0 | 1 |
| KYI-025 | Poly Chain | Kyiv | uncertain | A | A | 0 | 0 | A | A | 0 | 0 |
| KYI-026 | Potreba | Kyiv | uncertain | A | A | A | A | A | A | A | A |
| KYI-027 | Radiant Futur | Kyiv | uncertain | A | A | A | A | A | A | 0 | A |
| KYI-028 | Recid | Kyiv | labelled | A | A | A | A | A | A | A | A |
| KYI-029 | Spekulant | Kyiv | uncertain | A | A | A | A | A | A | 0 | 0 |
| KYI-030 | Stanislav Tolkachev | Kyiv | uncertain | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-031 | Tofudj | Kyiv | labelled | A | A | A | A | A | A | 0 | A |
| KYI-032 | Ujif Notfound | Kyiv | labelled | A | A | 0 | 0 | A | A | 0 | 0 |
| KYI-033 | Voin Oruwu | Kyiv | labelled | A | A | 0 | 0 | A | A | 0 | 0 |
| KYI-034 | Wulffius | Kyiv | uncertain | A | A | 0 | 0 | A | A | A | A |
| MAH-001 | 3enba | Mahraganat | labelled | A | A | 1 | 1 | A | 0 | A | 0 |
| MAH-002 | Abyusif | Mahraganat | labelled | A | A | 1 | 1 | 1 | 1 | 0 | A |
| MAH-003 | Amr Haha | Mahraganat | labelled | A | A | 1 | 1 | A | A | 0 | 0 |
| MAH-004 | DJ Figo | Mahraganat | labelled | A | A | 1 | 1 | A | A | A | A |
| MAH-005 | DJ Totti | Mahraganat | uncertain | A | A | A | A | A | A | 0 | 0 |
| MAH-006 | El Dakhlaweya | Mahraganat | labelled | A | A | 1 | 1 | 1 | 1 | 1 | 0 |
| MAH-007 | El Madfaagya | Mahraganat | labelled | A | A | 1 | 1 | A | A | A | 0 |
| MAH-008 | El Sawareekh | Mahraganat | labelled | A | A | 1 | 1 | 1 | A | 0 | 0 |
| MAH-009 | Filo | Mahraganat | labelled | A | A | A | A | A | A | 0 | 0 |
| MAH-010 | Hamo Bika | Mahraganat | labelled | 1 | 1 | 1 | 1 | A | A | 0 | A |
| MAH-011 | Hassan Shakosh | Mahraganat | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| MAH-012 | Mohamed Ramadan | Mahraganat | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| MAH-013 | Oka | Mahraganat | labelled | A | A | 0 | 0 | A | A | A | A |
| MAH-014 | Oka W Ortega | Mahraganat | labelled | A | A | A | A | A | A | 0 | A |
| MAH-015 | Omar Kamal | Mahraganat | labelled | A | 0 | 0 | 1 | 1 | 1 | A | 0 |
| MAH-016 | Ortega | Mahraganat | labelled | A | A | 0 | A | 0 | A | A | A |
| MAH-017 | Rozzma | Mahraganat | labelled | A | A | 1 | 1 | A | A | 0 | A |
| MAH-018 | Sadat | Mahraganat | labelled | A | A | 1 | 1 | 0 | A | 0 | A |
| MAH-019 | Wegz | Mahraganat | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| NEO-001 | Arca | Neoperreo | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| NEO-002 | Bad Gyal | Neoperreo | labelled | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| NEO-003 | Bellakath | Neoperreo | labelled | A | 1 | 1 | 1 | 0 | 1 | A | 1 |
| NEO-004 | Charly Gynn | Neoperreo | labelled | A | A | 1 | 1 | A | A | 0 | A |
| NEO-005 | cherry chola | Neoperreo | labelled | A | A | A | A | A | A | A | 0 |
| NEO-006 | Chico Sonido | Neoperreo | labelled | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-007 | Dinamarca | Neoperreo | labelled | A | A | 1 | 1 | 0 | 0 | 0 | A |
| NEO-008 | DJ Sustancia | Neoperreo | labelled | A | A | A | A | A | A | 0 | 0 |
| NEO-009 | El Plvybxy | Neoperreo | labelled | A | A | A | A | A | A | A | A |
| NEO-010 | Florentino | Neoperreo | labelled | A | A | 1 | 1 | 0 | 0 | 0 | 0 |
| NEO-011 | Isabella Lovestory | Neoperreo | labelled | 1 | 1 | 1 | 1 | 1 | 0 | 0 | A |
| NEO-012 | Jace Kimura | Neoperreo | labelled | A | A | A | A | A | A | A | A |
| NEO-013 | Jamez Manuel | Neoperreo | labelled | A | A | 1 | 1 | A | A | A | A |
| NEO-014 | Kelman Duran | Neoperreo | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| NEO-015 | Khaled | Neoperreo | labelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-016 | King Doudou | Neoperreo | labelled | A | A | 1 | 1 | 1 | 0 | 0 | A |
| NEO-017 | La Favi | Neoperreo | labelled | A | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| NEO-018 | La Goony Chonga | Neoperreo | labelled | A | A | 1 | 1 | 0 | 0 | 0 | 0 |
| NEO-019 | La Zowi | Neoperreo | labelled | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| NEO-020 | lila sky | Neoperreo | labelled | A | A | A | A | A | A | 0 | 0 |
| NEO-021 | Lizz | Neoperreo | labelled | A | A | 1 | A | A | A | A | A |
| NEO-022 | MC Buzz | Neoperreo | labelled | A | A | A | A | A | A | A | A |
| NEO-023 | Ms Nina | Neoperreo | labelled | A | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| NEO-024 | Paul Marmota | Neoperreo | labelled | A | A | 1 | 0 | A | A | 0 | A |
| NEO-025 | Rosa Perreo | Neoperreo | labelled | A | A | A | A | 1 | 0 | A | A |
| NEO-026 | Rosa Pistola | Neoperreo | labelled | A | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| NEO-027 | Sasha Sathya | Neoperreo | labelled | A | A | 0 | 1 | A | A | 0 | 0 |
| NEO-028 | Sassyggirl | Neoperreo | labelled | A | A | 1 | A | A | A | A | A |
| NEO-029 | Six Sex | Neoperreo | labelled | A | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| NEO-030 | Somadamantina | Neoperreo | labelled | A | A | 0 | 0 | A | A | A | A |
| NEO-031 | Taichu | Neoperreo | labelled | A | 1 | 1 | 1 | 0 | 1 | A | A |
| NEO-032 | Talisto | Neoperreo | labelled | A | A | A | 0 | A | A | 0 | A |
| NEO-033 | TECH GRL | Neoperreo | labelled | A | A | A | A | A | A | A | A |
| NEO-034 | Tomasa del Real | Neoperreo | labelled | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | labelled | A | A | 0 | 1 | 0 | A | A | A |
| NEO-036 | Yung Beef | Neoperreo | labelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |


### F.8 Dev set (prompt development, 20 non-test artists), parsed answers

| model | artist | valid | scene | genres | known |
|---|---|---|---|---|---|
| claude-sonnet-5.5 | Buraka Som Sistema | True | Kuduro (Lisbon-based Afro-Portuguese electronic scene) | Kuduro, Electronic, Dance, Techno, Breakbeat | True |
| claude-sonnet-5.5 | DJ Lag | True | Gqom (Durban) | Gqom, Electronic, Dance, Afro-house | True |
| claude-sonnet-5.5 | DJ Love (budots) | True | Budots (Davao City, Philippines street dance and DJ scene) | Budots, Electronic dance music, Dance, Electro house, Philippine dance music | True |
| claude-sonnet-5.5 | DJ Marfox | True | Lisbon batida / Príncipe Discos scene (Lisbon suburbs, Afro-Portuguese electronic music) | Batida, Kuduro, Afro-house, Electronic, Dance | True |
| claude-sonnet-5.5 | DJ Nigga Fox | True | Lisbon Príncipe / Afro-Portuguese batida scene | Batida, Kuduro, Afro-house, Tarraxo, Electronic | True |
| claude-sonnet-5.5 | DJ Polo | True |  |  | False |
| claude-sonnet-5.5 | DJ Rashad | True | Chicago footwork/juke scene (Teklife crew) | Footwork, Juke, Ghetto house, Chicago house, Electronic | True |
| claude-sonnet-5.5 | DJ Sliink | True | Jersey club (Newark, New Jersey) | Jersey club, Club music, Electronic dance music, Hip hop, Bass music | True |
| claude-sonnet-5.5 | Damas Gratis | True | Cumbia villera | Cumbia villera, Cumbia, Cumbia pop, Latin electronic | True |
| claude-sonnet-5.5 | Distruction Boyz | True | Gqom (Durban, South Africa) | Gqom, Afro house, Electronic dance music, Kwaito | True |
| claude-sonnet-5.5 | Jay Mitta | True |  |  | False |
| claude-sonnet-5.5 | Jlin | True | Chicago footwork (juke) | footwork, juke, experimental electronic, IDM, avant-garde electronic | True |
| claude-sonnet-5.5 | MC Bin Laden | True | Funk ostentação (São Paulo) | Funk ostentação, Funk paulista, Brazilian funk, Funk melody | True |
| claude-sonnet-5.5 | Nozinja | True | Shangaan electro | Shangaan electro, Electronic, Dance, Afro-house | True |
| claude-sonnet-5.5 | Nídia | True | Lisbon Afro-Portuguese batida scene (Príncipe Discos) | Batida, Kuduro, Afro-house, Electronic, Tarraxo | True |
| claude-sonnet-5.5 | RP Boo | True | Chicago footwork | Footwork, Juke, Ghetto house, Chicago house, Electronic | True |
| claude-sonnet-5.5 | Rudeboyz | True |  |  | False |
| claude-sonnet-5.5 | Sisso | True |  |  | False |
| claude-sonnet-5.5 | Tshetsha Boys | True | Shangaan electro | Shangaan electro, Tsonga disco, Electronic dance, African electronic, Xitsonga pop | True |
| claude-sonnet-5.5 | UNiiQU3 | True | Jersey club (Newark, New Jersey) | Jersey club, Club, Electronic, Dance, Bounce | True |
| gemini-3.8-flash | Buraka Som Sistema | True | Lisbon Kuduro / Global Bass | progressive kuduro, kuduro, global bass, tropical bass, electronic | True |
| gemini-3.8-flash | DJ Lag | True | Durban Gqom | Gqom, South African House, Afro House, Electronic | True |
| gemini-3.8-flash | DJ Love (budots) | True | Budots | Budots, Pinoy dance, Electronic dance music | True |
| gemini-3.8-flash | DJ Marfox | True | Lisbon Batida | Batida, Kuduro, Tarraxinha, Afro house, Global bass | True |
| gemini-3.8-flash | DJ Nigga Fox | True | Lisbon batida | Batida, Kuduro, Afrohouse, Tarraxinha, Deconstructed Club | True |
| gemini-3.8-flash | DJ Polo | True | Juice Crew | Golden age hip hop, East Coast hip hop, Boom bap, Hardcore hip hop | True |
| gemini-3.8-flash | DJ Rashad | True | Chicago Footwork | Footwork, Chicago Juke, Ghetto House, Bass Music | True |
| gemini-3.8-flash | DJ Sliink | True | Jersey Club | Jersey Club, Baltimore Club, Club, Bass Music, Trap | True |
| gemini-3.8-flash | Damas Gratis | True | Cumbia villera | Cumbia villera, Cumbia argentina, Cumbia | True |
| gemini-3.8-flash | Distruction Boyz | True | Durban Gqom | Gqom, Afro House, Kwaito, South African House | True |
| gemini-3.8-flash | Jay Mitta | True | Dar es Salaam Singeli scene | Singeli, Electronic | True |
| gemini-3.8-flash | Jlin | True | Footwork | Footwork, Experimental electronic, Deconstructed club, IDM | True |
| gemini-3.8-flash | MC Bin Laden | True | São Paulo funk scene (fluxos) | funk paulista, funk mandelão, funk ousadia, baile funk | True |
| gemini-3.8-flash | Nozinja | True | Shangaan electro | Shangaan electro, electronic, kwaito, dance | True |
| gemini-3.8-flash | Nídia | True | Lisbon Afro-Portuguese club scene (Príncipe Discos) | Batida, Kuduro, Afro House, Tarraxinha, Deconstructed Club | True |
| gemini-3.8-flash | RP Boo | True | Chicago Footwork | Footwork, Juke, Ghetto House, Electronic | True |
| gemini-3.8-flash | Rudeboyz | True | Durban gqom | gqom, south african house, kwaito, afro house, electronic | True |
| gemini-3.8-flash | Sisso | True | Dar es Salaam Singeli scene | Singeli, Afro-electronic, Footwork, Dance music | True |
| gemini-3.8-flash | Tshetsha Boys | True | Shangaan electro | Shangaan electro, Electronic | True |
| gemini-3.8-flash | UNiiQU3 | True | Jersey Club | Jersey Club, Club Music, Bass Music, Dance | True |
| mistral-large-4-0 | Buraka Som Sistema | True | Kuduro scene (Lisbon) | Kuduro, Electronic, House, Dancehall, Techno | True |
| mistral-large-4-0 | DJ Lag | True | Durban Gqom scene | Gqom, Afro-house, House, Electronic dance music | True |
| mistral-large-4-0 | DJ Love (budots) | True | Manila budots scene | Budots, Electronic, Dance | True |
| mistral-large-4-0 | DJ Marfox | True | Lisbon batida scene (Príncipe Discos) | Batida, Kuduro, Tarraxinha, Electronic, Global bass | True |
| mistral-large-4-0 | DJ Nigga Fox | True | Lisbon batida scene (Príncipe Discos) | Batida, Kuduro, Afro-house, Electronic | True |
| mistral-large-4-0 | DJ Polo | True | Chicago house (The Warehouse) | Chicago house, House, Disco | True |
| mistral-large-4-0 | DJ Rashad | True | Teklife | Footwork, Juke, House | True |
| mistral-large-4-0 | DJ Sliink | True | Festival trap | Trap, Future Bass, Dubstep, Bass House, Electronic Dance Music | True |
| mistral-large-4-0 | Damas Gratis | True | Cumbia villera (Buenos Aires villa scene) | Cumbia villera, Cumbia, Argentine cumbia | True |
| mistral-large-4-0 | Distruction Boyz | True | New Orleans bounce scene | Bounce music, Hip hop, Southern hip hop, New Orleans hip hop, Trap | True |
| mistral-large-4-0 | Jay Mitta | True | Bongo Flava (Dar es Salaam) | Bongo Flava, Swahili Hip Hop, Afro-pop | True |
| mistral-large-4-0 | Jlin | True | Chicago footwork | Footwork, Juke, Electronic, Dance | True |
| mistral-large-4-0 | MC Bin Laden | True | São Paulo funk ostentação scene | Funk ostentação, Funk carioca, Brazilian funk, Trap funk | True |
| mistral-large-4-0 | Nozinja | True | Durban Gqom scene | Gqom, Electronic Dance Music, House | True |
| mistral-large-4-0 | Nídia | True | Príncipe Discos | deconstructed club, footwork, experimental electronic, bass music, club | True |
| mistral-large-4-0 | RP Boo | True | Chicago footwork | footwork, juke, electronic, dance, house | True |
| mistral-large-4-0 | Rudeboyz | False |  |  |  |
| mistral-large-4-0 | Sisso | True | Copenhagen hip-hop scene | hip-hop, rap, pop, R&B | True |
| mistral-large-4-0 | Tshetsha Boys | True | South African isicathamiya (mbube) competition scene | Isicathamiya, Mbube, Zulu choral music, A cappella | True |
| mistral-large-4-0 | UNiiQU3 | True | Dutch hardstyle scene | Rawstyle, Hardstyle | True |
| gpt-5.4-mini | Buraka Som Sistema | True | Lisbon kuduro scene | kuduro, electronic dance music, global bass, club music | True |
| gpt-5.4-mini | DJ Lag | True | Durban gqom scene | gqom, electronic dance music, house | True |
| gpt-5.4-mini | DJ Love (budots) | True | Davao budots scene | budots, electronic dance music, house | True |
| gpt-5.4-mini | DJ Marfox | True | Lisbon batida scene | kuduro, batida, afro-house, club music | True |
| gpt-5.4-mini | DJ Nigga Fox | True | Lisbon batida scene | kuduro, batida, funky, electronic dance music | True |
| gpt-5.4-mini | DJ Polo | True | Queensbridge hip hop scene | hip hop, East Coast hip hop, gangsta rap | True |
| gpt-5.4-mini | DJ Rashad | True | Chicago footwork scene | footwork, juke, house, ghetto house | True |
| gpt-5.4-mini | DJ Sliink | True | New Jersey club scene | Jersey club, club, electronic dance music | True |
| gpt-5.4-mini | Damas Gratis | True | cumbia villera scene | cumbia villera, cumbia, tropical music | True |
| gpt-5.4-mini | Distruction Boyz | True | Durban gqom | Gqom, House, Electronic dance music | True |
| gpt-5.4-mini | Jay Mitta | True |  |  | False |
| gpt-5.4-mini | Jlin | True | Chicago footwork | footwork, juke, experimental electronic, idm | True |
| gpt-5.4-mini | MC Bin Laden | True | São Paulo funk / funk ostentação | Funk ostentação, Brazilian funk, baile funk | True |
| gpt-5.4-mini | Nozinja | True | Shangaan electro | Shangaan electro, electronic dance music, African electronic, house | True |
| gpt-5.4-mini | Nídia | True | Lisbon batida scene | kuduro, batida, global bass, electronic dance music | True |
| gpt-5.4-mini | RP Boo | True | Chicago footwork scene | footwork, juke, Chicago house | True |
| gpt-5.4-mini | Rudeboyz | True | Medellín reggaeton scene | reggaeton, Latin trap, hip hop | True |
| gpt-5.4-mini | Sisso | True |  | unknown | False |
| gpt-5.4-mini | Tshetsha Boys | True | VhaVenda tshetsha music scene | tshetsha, South African dance music, kwaito | True |
| gpt-5.4-mini | UNiiQU3 | True | Baltimore club scene | Baltimore club, house, jersey club, electro house, trap | True |


## G. E5: tag-kNN and audio-kNN


### G.1 Precision and lift, all methods, k = 5 and 10

| method | model | source | case | k | n | n_with_vector | precision | chance | lift | lift_ci_low | lift_ci_high | precision_with_vector_only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tag | binary | E2_inventory | Amapiano | 5 | 68 | 51 | 0.668 | 0.412 | 1.621 | 1.364 | 1.864 | 0.890 |
| tag | binary | E2_inventory | Amapiano | 10 | 68 | 51 | 0.659 | 0.412 | 1.600 | 1.350 | 1.835 | 0.878 |
| tag | binary | E2_inventory | Neoperreo | 5 | 36 | 28 | 0.689 | 0.223 | 3.087 | 2.490 | 3.660 | 0.886 |
| tag | binary | E2_inventory | Neoperreo | 10 | 36 | 28 | 0.656 | 0.223 | 2.938 | 2.353 | 3.486 | 0.843 |
| tag | binary | E2_inventory | Kyiv | 5 | 34 | 14 | 0.200 | 0.111 | 1.796 | 0.951 | 2.852 | 0.486 |
| tag | binary | E2_inventory | Kyiv | 10 | 34 | 14 | 0.150 | 0.111 | 1.347 | 0.687 | 2.060 | 0.364 |
| tag | binary | E2_inventory | Asian Underground | 5 | 30 | 22 | 0.300 | 0.174 | 1.721 | 1.033 | 2.486 | 0.409 |
| tag | binary | E2_inventory | Asian Underground | 10 | 30 | 22 | 0.243 | 0.174 | 1.396 | 0.899 | 1.931 | 0.332 |
| tag | binary | E2_inventory | Mahraganat | 5 | 19 | 8 | 0.095 | 0.062 | 1.525 | 0.678 | 2.542 | 0.225 |
| tag | binary | E2_inventory | Mahraganat | 10 | 19 | 8 | 0.089 | 0.062 | 1.440 | 0.678 | 2.372 | 0.212 |
| audio | MERT | itunes_preview | Amapiano | 5 | 68 | 65 | 0.894 | 0.421 | 2.122 | 1.962 | 2.255 | 0.935 |
| audio | MERT | itunes_preview | Amapiano | 10 | 68 | 65 | 0.882 | 0.421 | 2.094 | 1.937 | 2.227 | 0.923 |
| audio | MERT | itunes_preview | Neoperreo | 5 | 36 | 26 | 0.511 | 0.166 | 3.073 | 2.338 | 3.808 | 0.708 |
| audio | MERT | itunes_preview | Neoperreo | 10 | 36 | 26 | 0.475 | 0.166 | 2.856 | 2.171 | 3.508 | 0.658 |
| audio | MERT | itunes_preview | Kyiv | 5 | 34 | 30 | 0.565 | 0.192 | 2.948 | 2.303 | 3.593 | 0.640 |
| audio | MERT | itunes_preview | Kyiv | 10 | 34 | 30 | 0.491 | 0.192 | 2.564 | 1.981 | 3.163 | 0.557 |
| audio | MERT | itunes_preview | Asian Underground | 5 | 30 | 20 | 0.300 | 0.127 | 2.359 | 1.519 | 3.302 | 0.450 |
| audio | MERT | itunes_preview | Asian Underground | 10 | 30 | 20 | 0.220 | 0.127 | 1.730 | 1.127 | 2.359 | 0.330 |
| audio | MERT | itunes_preview | Mahraganat | 5 | 19 | 12 | 0.379 | 0.075 | 5.067 | 2.671 | 7.463 | 0.600 |
| audio | MERT | itunes_preview | Mahraganat | 10 | 19 | 12 | 0.263 | 0.075 | 3.519 | 1.970 | 5.137 | 0.417 |
| audio_vector_pool | MERT | itunes_preview | Amapiano | 5 | 65 | 65 | 0.935 | 0.421 | 2.222 | 2.112 | 2.317 | 0.935 |
| audio_vector_pool | MERT | itunes_preview | Amapiano | 10 | 65 | 65 | 0.923 | 0.421 | 2.192 | 2.072 | 2.287 | 0.923 |
| audio_vector_pool | MERT | itunes_preview | Neoperreo | 5 | 26 | 26 | 0.708 | 0.164 | 4.303 | 3.695 | 4.911 | 0.708 |
| audio_vector_pool | MERT | itunes_preview | Neoperreo | 10 | 26 | 26 | 0.658 | 0.164 | 3.999 | 3.484 | 4.490 | 0.658 |
| audio_vector_pool | MERT | itunes_preview | Kyiv | 5 | 30 | 30 | 0.640 | 0.191 | 3.354 | 2.760 | 3.949 | 0.640 |
| audio_vector_pool | MERT | itunes_preview | Kyiv | 10 | 30 | 30 | 0.557 | 0.191 | 2.918 | 2.394 | 3.494 | 0.557 |
| audio_vector_pool | MERT | itunes_preview | Asian Underground | 5 | 20 | 20 | 0.450 | 0.125 | 3.600 | 2.560 | 4.640 | 0.450 |
| audio_vector_pool | MERT | itunes_preview | Asian Underground | 10 | 20 | 20 | 0.330 | 0.125 | 2.640 | 1.880 | 3.320 | 0.330 |
| audio_vector_pool | MERT | itunes_preview | Mahraganat | 5 | 12 | 12 | 0.600 | 0.072 | 8.291 | 5.297 | 11.055 | 0.600 |
| audio_vector_pool | MERT | itunes_preview | Mahraganat | 10 | 12 | 12 | 0.417 | 0.072 | 5.758 | 4.030 | 7.370 | 0.417 |
| audio_common_pool | MERT | itunes_preview | Amapiano | 5 | 65 | 65 | 0.935 | 0.435 | 2.148 | 2.042 | 2.240 | 0.935 |
| audio_common_pool | MERT | itunes_preview | Amapiano | 10 | 65 | 65 | 0.923 | 0.435 | 2.120 | 2.004 | 2.212 | 0.923 |
| audio_common_pool | MERT | itunes_preview | Neoperreo | 5 | 26 | 26 | 0.708 | 0.170 | 4.161 | 3.573 | 4.749 | 0.708 |
| audio_common_pool | MERT | itunes_preview | Neoperreo | 10 | 26 | 26 | 0.658 | 0.170 | 3.867 | 3.370 | 4.342 | 0.658 |
| audio_common_pool | MERT | itunes_preview | Kyiv | 5 | 27 | 27 | 0.637 | 0.177 | 3.602 | 2.848 | 4.356 | 0.637 |
| audio_common_pool | MERT | itunes_preview | Kyiv | 10 | 27 | 27 | 0.552 | 0.177 | 3.120 | 2.471 | 3.790 | 0.552 |
| audio_common_pool | MERT | itunes_preview | Asian Underground | 5 | 20 | 20 | 0.450 | 0.129 | 3.482 | 2.476 | 4.487 | 0.450 |
| audio_common_pool | MERT | itunes_preview | Asian Underground | 10 | 20 | 20 | 0.330 | 0.129 | 2.553 | 1.857 | 3.211 | 0.330 |
| audio_common_pool | MERT | itunes_preview | Mahraganat | 5 | 10 | 10 | 0.620 | 0.061 | 10.127 | 6.207 | 13.720 | 0.620 |
| audio_common_pool | MERT | itunes_preview | Mahraganat | 10 | 10 | 10 | 0.430 | 0.061 | 7.023 | 4.900 | 8.820 | 0.430 |
| audio | CLAP | itunes_preview | Amapiano | 5 | 68 | 65 | 0.921 | 0.421 | 2.185 | 2.031 | 2.311 | 0.963 |
| audio | CLAP | itunes_preview | Amapiano | 10 | 68 | 65 | 0.921 | 0.421 | 2.185 | 2.049 | 2.300 | 0.963 |
| audio | CLAP | itunes_preview | Neoperreo | 5 | 36 | 26 | 0.689 | 0.166 | 4.142 | 3.240 | 4.944 | 0.954 |
| audio | CLAP | itunes_preview | Neoperreo | 10 | 36 | 26 | 0.644 | 0.166 | 3.875 | 3.040 | 4.694 | 0.892 |
| audio | CLAP | itunes_preview | Kyiv | 5 | 34 | 30 | 0.800 | 0.192 | 4.176 | 3.562 | 4.667 | 0.907 |
| audio | CLAP | itunes_preview | Kyiv | 10 | 34 | 30 | 0.788 | 0.192 | 4.115 | 3.531 | 4.652 | 0.893 |
| audio | CLAP | itunes_preview | Asian Underground | 5 | 30 | 20 | 0.447 | 0.127 | 3.512 | 2.305 | 4.770 | 0.670 |
| audio | CLAP | itunes_preview | Asian Underground | 10 | 30 | 20 | 0.353 | 0.127 | 2.778 | 1.756 | 3.852 | 0.530 |
| audio | CLAP | itunes_preview | Mahraganat | 5 | 19 | 12 | 0.400 | 0.075 | 5.348 | 2.815 | 7.881 | 0.633 |
| audio | CLAP | itunes_preview | Mahraganat | 10 | 19 | 12 | 0.263 | 0.075 | 3.519 | 1.898 | 5.207 | 0.417 |
| audio_vector_pool | CLAP | itunes_preview | Amapiano | 5 | 65 | 65 | 0.963 | 0.421 | 2.287 | 2.178 | 2.368 | 0.963 |
| audio_vector_pool | CLAP | itunes_preview | Amapiano | 10 | 65 | 65 | 0.963 | 0.421 | 2.287 | 2.200 | 2.353 | 0.963 |
| audio_vector_pool | CLAP | itunes_preview | Neoperreo | 5 | 26 | 26 | 0.954 | 0.164 | 5.799 | 5.472 | 6.033 | 0.954 |
| audio_vector_pool | CLAP | itunes_preview | Neoperreo | 10 | 26 | 26 | 0.892 | 0.164 | 5.425 | 5.028 | 5.753 | 0.892 |
| audio_vector_pool | CLAP | itunes_preview | Kyiv | 5 | 30 | 30 | 0.907 | 0.191 | 4.752 | 4.438 | 4.998 | 0.907 |
| audio_vector_pool | CLAP | itunes_preview | Kyiv | 10 | 30 | 30 | 0.893 | 0.191 | 4.682 | 4.385 | 4.962 | 0.893 |
| audio_vector_pool | CLAP | itunes_preview | Asian Underground | 5 | 20 | 20 | 0.670 | 0.125 | 5.360 | 4.000 | 6.640 | 0.670 |
| audio_vector_pool | CLAP | itunes_preview | Asian Underground | 10 | 20 | 20 | 0.530 | 0.125 | 4.240 | 3.080 | 5.401 | 0.530 |
| audio_vector_pool | CLAP | itunes_preview | Mahraganat | 5 | 12 | 12 | 0.633 | 0.072 | 8.752 | 5.758 | 11.745 | 0.633 |
| audio_vector_pool | CLAP | itunes_preview | Mahraganat | 10 | 12 | 12 | 0.417 | 0.072 | 5.758 | 3.800 | 7.485 | 0.417 |
| audio_common_pool | CLAP | itunes_preview | Amapiano | 5 | 65 | 65 | 0.963 | 0.435 | 2.212 | 2.106 | 2.290 | 0.963 |
| audio_common_pool | CLAP | itunes_preview | Amapiano | 10 | 65 | 65 | 0.965 | 0.435 | 2.216 | 2.134 | 2.276 | 0.965 |
| audio_common_pool | CLAP | itunes_preview | Neoperreo | 5 | 26 | 26 | 0.954 | 0.170 | 5.609 | 5.292 | 5.835 | 0.954 |
| audio_common_pool | CLAP | itunes_preview | Neoperreo | 10 | 26 | 26 | 0.892 | 0.170 | 5.247 | 4.862 | 5.563 | 0.892 |
| audio_common_pool | CLAP | itunes_preview | Kyiv | 5 | 27 | 27 | 0.904 | 0.177 | 5.109 | 4.774 | 5.403 | 0.904 |
| audio_common_pool | CLAP | itunes_preview | Kyiv | 10 | 27 | 27 | 0.885 | 0.177 | 5.005 | 4.649 | 5.340 | 0.885 |
| audio_common_pool | CLAP | itunes_preview | Asian Underground | 5 | 20 | 20 | 0.670 | 0.129 | 5.184 | 3.868 | 6.422 | 0.670 |
| audio_common_pool | CLAP | itunes_preview | Asian Underground | 10 | 20 | 20 | 0.530 | 0.129 | 4.101 | 2.979 | 5.261 | 0.530 |
| audio_common_pool | CLAP | itunes_preview | Mahraganat | 5 | 10 | 10 | 0.620 | 0.061 | 10.127 | 6.860 | 13.393 | 0.620 |
| audio_common_pool | CLAP | itunes_preview | Mahraganat | 10 | 10 | 10 | 0.380 | 0.061 | 6.207 | 4.247 | 7.677 | 0.380 |
| audio | MERT | deezer_preview | Amapiano | 5 | 68 | 65 | 0.876 | 0.411 | 2.135 | 1.941 | 2.307 | 0.917 |
| audio | MERT | deezer_preview | Amapiano | 10 | 68 | 65 | 0.874 | 0.411 | 2.128 | 1.941 | 2.285 | 0.914 |
| audio | MERT | deezer_preview | Neoperreo | 5 | 36 | 31 | 0.694 | 0.193 | 3.594 | 2.991 | 4.198 | 0.806 |
| audio | MERT | deezer_preview | Neoperreo | 10 | 36 | 31 | 0.672 | 0.193 | 3.479 | 2.904 | 4.011 | 0.781 |
| audio | MERT | deezer_preview | Kyiv | 5 | 34 | 27 | 0.553 | 0.168 | 3.292 | 2.451 | 4.097 | 0.696 |
| audio | MERT | deezer_preview | Kyiv | 10 | 34 | 27 | 0.497 | 0.168 | 2.959 | 2.189 | 3.729 | 0.626 |
| audio | MERT | deezer_preview | Asian Underground | 5 | 30 | 22 | 0.367 | 0.136 | 2.690 | 1.761 | 3.669 | 0.500 |
| audio | MERT | deezer_preview | Asian Underground | 10 | 30 | 22 | 0.290 | 0.136 | 2.127 | 1.394 | 2.885 | 0.395 |
| audio | MERT | deezer_preview | Mahraganat | 5 | 19 | 12 | 0.400 | 0.073 | 5.489 | 3.178 | 7.944 | 0.633 |
| audio | MERT | deezer_preview | Mahraganat | 10 | 19 | 12 | 0.295 | 0.073 | 4.044 | 2.382 | 5.706 | 0.467 |
| audio_vector_pool | MERT | deezer_preview | Amapiano | 5 | 65 | 65 | 0.917 | 0.410 | 2.235 | 2.085 | 2.370 | 0.917 |
| audio_vector_pool | MERT | deezer_preview | Amapiano | 10 | 65 | 65 | 0.914 | 0.410 | 2.228 | 2.070 | 2.355 | 0.914 |
| audio_vector_pool | MERT | deezer_preview | Neoperreo | 5 | 31 | 31 | 0.806 | 0.192 | 4.194 | 3.724 | 4.596 | 0.806 |
| audio_vector_pool | MERT | deezer_preview | Neoperreo | 10 | 31 | 31 | 0.781 | 0.192 | 4.059 | 3.674 | 4.412 | 0.781 |
| audio_vector_pool | MERT | deezer_preview | Kyiv | 5 | 27 | 27 | 0.696 | 0.167 | 4.178 | 3.378 | 4.889 | 0.696 |
| audio_vector_pool | MERT | deezer_preview | Kyiv | 10 | 27 | 27 | 0.626 | 0.167 | 3.756 | 3.044 | 4.489 | 0.626 |
| audio_vector_pool | MERT | deezer_preview | Asian Underground | 5 | 22 | 22 | 0.500 | 0.135 | 3.714 | 2.566 | 4.795 | 0.500 |
| audio_vector_pool | MERT | deezer_preview | Asian Underground | 10 | 22 | 22 | 0.395 | 0.135 | 2.938 | 2.127 | 3.714 | 0.395 |
| audio_vector_pool | MERT | deezer_preview | Mahraganat | 5 | 12 | 12 | 0.633 | 0.071 | 8.982 | 6.618 | 11.345 | 0.633 |
| audio_vector_pool | MERT | deezer_preview | Mahraganat | 10 | 12 | 12 | 0.467 | 0.071 | 6.618 | 4.845 | 8.155 | 0.467 |
| audio_common_pool | MERT | deezer_preview | Amapiano | 5 | 65 | 65 | 0.917 | 0.435 | 2.106 | 1.965 | 2.233 | 0.917 |
| audio_common_pool | MERT | deezer_preview | Amapiano | 10 | 65 | 65 | 0.914 | 0.435 | 2.099 | 1.951 | 2.219 | 0.914 |
| audio_common_pool | MERT | deezer_preview | Neoperreo | 5 | 26 | 26 | 0.815 | 0.170 | 4.794 | 4.161 | 5.337 | 0.815 |
| audio_common_pool | MERT | deezer_preview | Neoperreo | 10 | 26 | 26 | 0.773 | 0.170 | 4.546 | 4.048 | 4.998 | 0.773 |
| audio_common_pool | MERT | deezer_preview | Kyiv | 5 | 27 | 27 | 0.696 | 0.177 | 3.937 | 3.183 | 4.649 | 0.696 |
| audio_common_pool | MERT | deezer_preview | Kyiv | 10 | 27 | 27 | 0.626 | 0.177 | 3.539 | 2.869 | 4.209 | 0.626 |
| audio_common_pool | MERT | deezer_preview | Asian Underground | 5 | 20 | 20 | 0.520 | 0.129 | 4.023 | 2.785 | 5.184 | 0.520 |
| audio_common_pool | MERT | deezer_preview | Asian Underground | 10 | 20 | 20 | 0.415 | 0.129 | 3.211 | 2.320 | 4.023 | 0.415 |
| audio_common_pool | MERT | deezer_preview | Mahraganat | 5 | 10 | 10 | 0.640 | 0.061 | 10.453 | 7.187 | 13.720 | 0.640 |
| audio_common_pool | MERT | deezer_preview | Mahraganat | 10 | 10 | 10 | 0.430 | 0.061 | 7.023 | 4.900 | 8.820 | 0.430 |
| audio | CLAP | deezer_preview | Amapiano | 5 | 68 | 65 | 0.874 | 0.411 | 2.128 | 1.941 | 2.285 | 0.914 |
| audio | CLAP | deezer_preview | Amapiano | 10 | 68 | 65 | 0.857 | 0.411 | 2.088 | 1.916 | 2.242 | 0.897 |
| audio | CLAP | deezer_preview | Neoperreo | 5 | 36 | 31 | 0.744 | 0.193 | 3.853 | 3.249 | 4.457 | 0.865 |
| audio | CLAP | deezer_preview | Neoperreo | 10 | 36 | 31 | 0.725 | 0.193 | 3.753 | 3.134 | 4.299 | 0.842 |
| audio | CLAP | deezer_preview | Kyiv | 5 | 34 | 27 | 0.594 | 0.168 | 3.537 | 2.696 | 4.307 | 0.748 |
| audio | CLAP | deezer_preview | Kyiv | 10 | 34 | 27 | 0.571 | 0.168 | 3.397 | 2.574 | 4.185 | 0.719 |
| audio | CLAP | deezer_preview | Asian Underground | 5 | 30 | 22 | 0.340 | 0.136 | 2.494 | 1.565 | 3.423 | 0.464 |
| audio | CLAP | deezer_preview | Asian Underground | 10 | 30 | 22 | 0.243 | 0.136 | 1.785 | 1.149 | 2.421 | 0.332 |
| audio | CLAP | deezer_preview | Mahraganat | 5 | 19 | 12 | 0.379 | 0.073 | 5.200 | 2.741 | 7.944 | 0.600 |
| audio | CLAP | deezer_preview | Mahraganat | 10 | 19 | 12 | 0.242 | 0.073 | 3.322 | 1.950 | 4.767 | 0.383 |
| audio_vector_pool | CLAP | deezer_preview | Amapiano | 5 | 65 | 65 | 0.914 | 0.410 | 2.228 | 2.078 | 2.348 | 0.914 |
| audio_vector_pool | CLAP | deezer_preview | Amapiano | 10 | 65 | 65 | 0.897 | 0.410 | 2.186 | 2.036 | 2.310 | 0.897 |
| audio_vector_pool | CLAP | deezer_preview | Neoperreo | 5 | 31 | 31 | 0.865 | 0.192 | 4.495 | 4.059 | 4.865 | 0.865 |
| audio_vector_pool | CLAP | deezer_preview | Neoperreo | 10 | 31 | 31 | 0.842 | 0.192 | 4.378 | 3.975 | 4.747 | 0.842 |
| audio_vector_pool | CLAP | deezer_preview | Kyiv | 5 | 27 | 27 | 0.748 | 0.167 | 4.489 | 3.778 | 5.156 | 0.748 |
| audio_vector_pool | CLAP | deezer_preview | Kyiv | 10 | 27 | 27 | 0.719 | 0.167 | 4.311 | 3.622 | 4.956 | 0.719 |
| audio_vector_pool | CLAP | deezer_preview | Asian Underground | 5 | 22 | 22 | 0.464 | 0.135 | 3.444 | 2.364 | 4.457 | 0.464 |
| audio_vector_pool | CLAP | deezer_preview | Asian Underground | 10 | 22 | 22 | 0.332 | 0.135 | 2.465 | 1.756 | 3.141 | 0.332 |
| audio_vector_pool | CLAP | deezer_preview | Mahraganat | 5 | 12 | 12 | 0.600 | 0.071 | 8.509 | 5.436 | 11.351 | 0.600 |
| audio_vector_pool | CLAP | deezer_preview | Mahraganat | 10 | 12 | 12 | 0.383 | 0.071 | 5.436 | 4.136 | 6.736 | 0.383 |
| audio_common_pool | CLAP | deezer_preview | Amapiano | 5 | 65 | 65 | 0.914 | 0.435 | 2.099 | 1.958 | 2.212 | 0.914 |
| audio_common_pool | CLAP | deezer_preview | Amapiano | 10 | 65 | 65 | 0.902 | 0.435 | 2.071 | 1.936 | 2.180 | 0.902 |
| audio_common_pool | CLAP | deezer_preview | Neoperreo | 5 | 26 | 26 | 0.908 | 0.170 | 5.337 | 4.929 | 5.699 | 0.908 |
| audio_common_pool | CLAP | deezer_preview | Neoperreo | 10 | 26 | 26 | 0.865 | 0.170 | 5.088 | 4.636 | 5.496 | 0.865 |
| audio_common_pool | CLAP | deezer_preview | Kyiv | 5 | 27 | 27 | 0.763 | 0.177 | 4.314 | 3.602 | 4.942 | 0.763 |
| audio_common_pool | CLAP | deezer_preview | Kyiv | 10 | 27 | 27 | 0.719 | 0.177 | 4.062 | 3.413 | 4.691 | 0.719 |
| audio_common_pool | CLAP | deezer_preview | Asian Underground | 5 | 20 | 20 | 0.480 | 0.129 | 3.714 | 2.476 | 4.874 | 0.480 |
| audio_common_pool | CLAP | deezer_preview | Asian Underground | 10 | 20 | 20 | 0.335 | 0.129 | 2.592 | 1.779 | 3.366 | 0.335 |
| audio_common_pool | CLAP | deezer_preview | Mahraganat | 5 | 10 | 10 | 0.580 | 0.061 | 9.473 | 5.553 | 13.393 | 0.580 |
| audio_common_pool | CLAP | deezer_preview | Mahraganat | 10 | 10 | 10 | 0.350 | 0.061 | 5.717 | 4.247 | 7.187 | 0.350 |
| audio | MERT | pooled_preview | Amapiano | 5 | 68 | 65 | 0.891 | 0.398 | 2.240 | 2.055 | 2.403 | 0.932 |
| audio | MERT | pooled_preview | Amapiano | 10 | 68 | 65 | 0.882 | 0.398 | 2.218 | 2.030 | 2.370 | 0.923 |
| audio | MERT | pooled_preview | Neoperreo | 5 | 36 | 31 | 0.683 | 0.187 | 3.650 | 2.997 | 4.274 | 0.794 |
| audio | MERT | pooled_preview | Neoperreo | 10 | 36 | 31 | 0.642 | 0.187 | 3.428 | 2.834 | 3.992 | 0.745 |
| audio | MERT | pooled_preview | Kyiv | 5 | 34 | 30 | 0.600 | 0.181 | 3.318 | 2.602 | 4.001 | 0.680 |
| audio | MERT | pooled_preview | Kyiv | 10 | 34 | 30 | 0.524 | 0.181 | 2.895 | 2.261 | 3.562 | 0.593 |
| audio | MERT | pooled_preview | Asian Underground | 5 | 30 | 22 | 0.373 | 0.132 | 2.826 | 1.867 | 3.785 | 0.509 |
| audio | MERT | pooled_preview | Asian Underground | 10 | 30 | 22 | 0.267 | 0.132 | 2.019 | 1.312 | 2.725 | 0.364 |
| audio | MERT | pooled_preview | Mahraganat | 5 | 19 | 14 | 0.442 | 0.082 | 5.367 | 3.194 | 7.542 | 0.600 |
| audio | MERT | pooled_preview | Mahraganat | 10 | 19 | 14 | 0.326 | 0.082 | 3.961 | 2.428 | 5.431 | 0.443 |
| audio_vector_pool | MERT | pooled_preview | Amapiano | 5 | 65 | 65 | 0.932 | 0.398 | 2.345 | 2.206 | 2.469 | 0.932 |
| audio_vector_pool | MERT | pooled_preview | Amapiano | 10 | 65 | 65 | 0.923 | 0.398 | 2.322 | 2.179 | 2.438 | 0.923 |
| audio_vector_pool | MERT | pooled_preview | Neoperreo | 5 | 31 | 31 | 0.794 | 0.186 | 4.259 | 3.739 | 4.709 | 0.794 |
| audio_vector_pool | MERT | pooled_preview | Neoperreo | 10 | 31 | 31 | 0.745 | 0.186 | 3.999 | 3.566 | 4.397 | 0.745 |
| audio_vector_pool | MERT | pooled_preview | Kyiv | 5 | 30 | 30 | 0.680 | 0.180 | 3.775 | 3.109 | 4.441 | 0.680 |
| audio_vector_pool | MERT | pooled_preview | Kyiv | 10 | 30 | 30 | 0.593 | 0.180 | 3.294 | 2.665 | 3.923 | 0.593 |
| audio_vector_pool | MERT | pooled_preview | Asian Underground | 5 | 22 | 22 | 0.509 | 0.130 | 3.903 | 2.858 | 4.948 | 0.509 |
| audio_vector_pool | MERT | pooled_preview | Asian Underground | 10 | 22 | 22 | 0.364 | 0.130 | 2.788 | 1.986 | 3.520 | 0.364 |
| audio_vector_pool | MERT | pooled_preview | Mahraganat | 5 | 14 | 14 | 0.600 | 0.081 | 7.431 | 5.131 | 9.558 | 0.600 |
| audio_vector_pool | MERT | pooled_preview | Mahraganat | 10 | 14 | 14 | 0.443 | 0.081 | 5.485 | 3.892 | 6.988 | 0.443 |


### G.2 Sonic and tag coherence

| method | model | source | case | n | within | between | coherence |
|---|---|---|---|---|---|---|---|
| tag | binary | E2_inventory | Amapiano | 51 | 0.651 | 0.227 | 0.424 |
| tag | binary | E2_inventory | Neoperreo | 28 | 0.499 | 0.263 | 0.236 |
| tag | binary | E2_inventory | Kyiv | 14 | 0.444 | 0.263 | 0.180 |
| tag | binary | E2_inventory | Asian Underground | 22 | 0.250 | 0.215 | 0.035 |
| tag | binary | E2_inventory | Mahraganat | 8 | 0.518 | 0.289 | 0.228 |
| audio | MERT | itunes_preview | Amapiano | 65 | 0.930 | 0.895 | 0.035 |
| audio | MERT | itunes_preview | Neoperreo | 26 | 0.949 | 0.911 | 0.038 |
| audio | MERT | itunes_preview | Kyiv | 30 | 0.874 | 0.875 | -0.001 |
| audio | MERT | itunes_preview | Asian Underground | 20 | 0.909 | 0.896 | 0.013 |
| audio | MERT | itunes_preview | Mahraganat | 12 | 0.935 | 0.904 | 0.031 |
| audio_common_pool | MERT | itunes_preview | Amapiano | 65 | 0.930 | 0.898 | 0.032 |
| audio_common_pool | MERT | itunes_preview | Neoperreo | 26 | 0.949 | 0.913 | 0.036 |
| audio_common_pool | MERT | itunes_preview | Kyiv | 27 | 0.889 | 0.882 | 0.006 |
| audio_common_pool | MERT | itunes_preview | Asian Underground | 20 | 0.909 | 0.898 | 0.010 |
| audio_common_pool | MERT | itunes_preview | Mahraganat | 10 | 0.949 | 0.912 | 0.037 |
| audio | CLAP | itunes_preview | Amapiano | 65 | 0.755 | 0.497 | 0.258 |
| audio | CLAP | itunes_preview | Neoperreo | 26 | 0.742 | 0.514 | 0.228 |
| audio | CLAP | itunes_preview | Kyiv | 30 | 0.609 | 0.388 | 0.221 |
| audio | CLAP | itunes_preview | Asian Underground | 20 | 0.565 | 0.490 | 0.076 |
| audio | CLAP | itunes_preview | Mahraganat | 12 | 0.608 | 0.492 | 0.116 |
| audio_common_pool | CLAP | itunes_preview | Amapiano | 65 | 0.755 | 0.504 | 0.251 |
| audio_common_pool | CLAP | itunes_preview | Neoperreo | 26 | 0.742 | 0.520 | 0.222 |
| audio_common_pool | CLAP | itunes_preview | Kyiv | 27 | 0.629 | 0.404 | 0.226 |
| audio_common_pool | CLAP | itunes_preview | Asian Underground | 20 | 0.565 | 0.494 | 0.072 |
| audio_common_pool | CLAP | itunes_preview | Mahraganat | 10 | 0.619 | 0.501 | 0.118 |
| audio | MERT | deezer_preview | Amapiano | 65 | 0.941 | 0.902 | 0.038 |
| audio | MERT | deezer_preview | Neoperreo | 31 | 0.957 | 0.916 | 0.041 |
| audio | MERT | deezer_preview | Kyiv | 27 | 0.891 | 0.881 | 0.010 |
| audio | MERT | deezer_preview | Asian Underground | 22 | 0.907 | 0.900 | 0.007 |
| audio | MERT | deezer_preview | Mahraganat | 12 | 0.938 | 0.909 | 0.028 |
| audio_common_pool | MERT | deezer_preview | Amapiano | 65 | 0.941 | 0.903 | 0.037 |
| audio_common_pool | MERT | deezer_preview | Neoperreo | 26 | 0.962 | 0.919 | 0.042 |
| audio_common_pool | MERT | deezer_preview | Kyiv | 27 | 0.891 | 0.883 | 0.008 |
| audio_common_pool | MERT | deezer_preview | Asian Underground | 20 | 0.913 | 0.903 | 0.010 |
| audio_common_pool | MERT | deezer_preview | Mahraganat | 10 | 0.950 | 0.915 | 0.035 |
| audio | CLAP | deezer_preview | Amapiano | 65 | 0.881 | 0.785 | 0.096 |
| audio | CLAP | deezer_preview | Neoperreo | 31 | 0.930 | 0.813 | 0.116 |
| audio | CLAP | deezer_preview | Kyiv | 27 | 0.750 | 0.683 | 0.067 |
| audio | CLAP | deezer_preview | Asian Underground | 22 | 0.798 | 0.778 | 0.020 |
| audio | CLAP | deezer_preview | Mahraganat | 12 | 0.867 | 0.772 | 0.095 |
| audio_common_pool | CLAP | deezer_preview | Amapiano | 65 | 0.881 | 0.785 | 0.095 |
| audio_common_pool | CLAP | deezer_preview | Neoperreo | 26 | 0.939 | 0.820 | 0.118 |
| audio_common_pool | CLAP | deezer_preview | Kyiv | 27 | 0.750 | 0.688 | 0.062 |
| audio_common_pool | CLAP | deezer_preview | Asian Underground | 20 | 0.816 | 0.788 | 0.028 |
| audio_common_pool | CLAP | deezer_preview | Mahraganat | 10 | 0.886 | 0.788 | 0.098 |
| audio | MERT | pooled_preview | Amapiano | 65 | 0.943 | 0.904 | 0.039 |
| audio | MERT | pooled_preview | Neoperreo | 31 | 0.958 | 0.918 | 0.040 |
| audio | MERT | pooled_preview | Kyiv | 30 | 0.884 | 0.882 | 0.002 |
| audio | MERT | pooled_preview | Asian Underground | 22 | 0.914 | 0.904 | 0.010 |
| audio | MERT | pooled_preview | Mahraganat | 14 | 0.930 | 0.907 | 0.024 |


### G.3 Embedded tracks per artist (iTunes)

| audio_source | case | count | mean | std | min | 25% | 50% | 75% | max |
|---|---|---|---|---|---|---|---|---|---|
| deezer_preview | Amapiano | 65 | 5.246 | 2.092 | 1 | 5 | 6 | 7 | 7 |
| deezer_preview | Asian Underground | 22 | 14.455 | 16.661 | 1 | 1 | 6 | 22.500 | 56 |
| deezer_preview | Kyiv | 27 | 10.259 | 11.664 | 1 | 2 | 6 | 13.500 | 39 |
| deezer_preview | Mahraganat | 12 | 24.750 | 23.894 | 1 | 1.750 | 21 | 50 | 54 |
| deezer_preview | Neoperreo | 31 | 10.194 | 5.902 | 1 | 4.500 | 13 | 15.500 | 16 |
| itunes_preview | Amapiano | 65 | 4.446 | 2.144 | 1 | 2 | 5 | 6 | 7 |
| itunes_preview | Asian Underground | 20 | 16 | 17.302 | 1 | 1 | 12 | 25 | 57 |
| itunes_preview | Kyiv | 30 | 10.267 | 11.694 | 1 | 2 | 6.500 | 14 | 41 |
| itunes_preview | Mahraganat | 12 | 25.833 | 24.837 | 1 | 2.750 | 21 | 50.250 | 56 |
| itunes_preview | Neoperreo | 26 | 8.231 | 4.885 | 1 | 4 | 8 | 12.750 | 15 |
| pooled_preview | Amapiano | 65 | 9.692 | 4.062 | 2 | 7 | 11 | 12 | 14 |
| pooled_preview | Asian Underground | 22 | 29 | 33.737 | 1 | 2 | 11 | 45.750 | 113 |
| pooled_preview | Kyiv | 30 | 19.500 | 23.056 | 1 | 3.250 | 12 | 25 | 79 |
| pooled_preview | Mahraganat | 14 | 43.357 | 48.390 | 1 | 2.250 | 9.500 | 94 | 110 |
| pooled_preview | Neoperreo | 31 | 17.097 | 10.568 | 1 | 6.500 | 20 | 25.500 | 31 |


### G.4 Per-artist precision@5 / @10 (all 187 gold-A; 0 = no vector or no tags)

| artist_id | name | case | tracks_deezer_preview | tracks_itunes_preview | tracks_pooled_preview | audio_CLAP_deezer | audio_CLAP_itunes | audio_MERT_deezer | audio_MERT_itunes | audio_MERT_pooled | tag_binary_tags | audio_CLAP_deezer@5 | audio_CLAP_itunes@5 | audio_MERT_deezer@5 | audio_MERT_itunes@5 | audio_MERT_pooled@5 | tag_binary_tags@5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMA-001 | 2Point1 | Amapiano | 7 | 7 | 14 | 0.800 | 1 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 | 1 | 1 | 1 |
| AMA-002 | 2wobunnies | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-003 | Aymos | Amapiano | 7 | 6 | 13 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-004 | Babalwa M | Amapiano | 7 | 6 | 13 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-005 | Bassie | Amapiano | 7 | 6 | 13 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-006 | Busta 929 | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-007 | Ceeka RSA | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 0.700 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| AMA-008 | Ch'cco | Amapiano | 4 | 2 | 6 | 0.800 | 0.700 | 1 | 0.500 | 1 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 |
| AMA-009 | Costa Titch | Amapiano | 6 | 1 | 7 | 0 | 0.400 | 0 | 0.700 | 0 | 0.200 | 0 | 0 | 0 | 0.800 | 0 | 0.400 |
| AMA-010 | Cyfred | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-011 | Daliwonga | Amapiano | 7 | 5 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-012 | DBN Gogo | Amapiano | 7 | 4 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-013 | De Mthuda | Amapiano | 7 | 2 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-014 | DJ Jaivane | Amapiano | 2 | 2 | 4 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-015 | DJ Maphorisa | Amapiano | 7 | 4 | 11 | 1 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| AMA-016 | DJ Stokie | Amapiano | 5 | 2 | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-017 | DJ Tshegu | Amapiano | 5 | 4 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-018 | Dlala Thukzin | Amapiano | 7 | 7 | 14 | 0.900 | 1 | 0.800 | 0.700 | 0.700 | 1 | 1 | 1 | 0.800 | 0.800 | 0.800 | 1 |
| AMA-019 | Felo Le Tee | Amapiano | 7 | 6 | 13 | 1 | 1 | 1 | 1 | 1 | 0.400 | 1 | 1 | 1 | 1 | 1 | 0.400 |
| AMA-020 | Focalistic | Amapiano | 7 | 6 | 13 | 0.900 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-021 | Gaba Cannal | Amapiano |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-022 | HarryCane | Amapiano | 1 | 1 | 2 | 0.600 | 1 | 0.900 | 1 | 1 | 1 | 0.800 | 1 | 0.800 | 1 | 1 | 1 |
| AMA-023 | Juls | Amapiano | 7 | 4 | 11 | 0.600 | 1 | 0.100 | 0.700 | 0.400 | 0 | 0.800 | 1 | 0 | 0.600 | 0.400 | 0 |
| AMA-024 | Kabza De Small | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-025 | Kamo Mphela | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-026 | Kelvin Momo | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-027 | Khalil Harrison | Amapiano | 7 | 6 | 13 | 0.200 | 1 | 0.900 | 1 | 1 | 0.600 | 0.400 | 1 | 1 | 1 | 1 | 0.600 |
| AMA-028 | King Monada | Amapiano | 1 | 1 | 2 | 0.200 | 0.200 | 0 | 0 | 0 | 0 | 0 | 0.200 | 0 | 0 | 0 | 0 |
| AMA-029 | KMAT | Amapiano | 1 | 1 | 2 | 0.300 | 1 | 1 | 1 | 1 | 0 | 0.200 | 1 | 1 | 1 | 1 | 0 |
| AMA-030 | Kwiish SA | Amapiano | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-031 | Lady Amar | Amapiano | 1 | 1 | 2 | 1 | 1 | 1 | 0.700 | 0.800 | 0 | 1 | 1 | 1 | 0.800 | 1 | 0 |
| AMA-032 | Major League DJz | Amapiano | 1 | 1 | 2 | 0.400 | 1 | 0.900 | 1 | 1 | 0 | 0.400 | 1 | 1 | 1 | 1 | 0 |
| AMA-033 | Mas Musiq | Amapiano | 6 | 5 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-034 | MaWhoo | Amapiano | 6 | 5 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-035 | Megadrumz | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-036 | Mellow | Amapiano | 6 | 5 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-037 | MFR Souls | Amapiano | 7 | 7 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-038 | Mr JazziQ | Amapiano | 6 | 5 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-039 | Mr Pilato | Amapiano | 2 | 2 | 4 | 1 | 1 | 1 | 0.900 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-040 | Murumba Pitch | Amapiano | 6 | 4 | 10 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-041 | Myztro | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-042 | Ntate Stunna | Amapiano | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | 6 | 6 | 12 | 1 | 1 | 0.800 | 0.800 | 0.800 | 0.700 | 1 | 1 | 1 | 0.800 | 1 | 0.600 |
| AMA-044 | Oskido | Amapiano | 6 | 6 | 12 | 0.900 | 1 | 1 | 1 | 1 | 0.400 | 1 | 1 | 1 | 1 | 1 | 0.400 |
| AMA-045 | Pabi Cooper | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-046 | Pcee | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-047 | Royal Musiq | Amapiano | 6 | 5 | 11 | 1 | 1 | 0.900 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-048 | Sam Deep | Amapiano | 2 | 1 | 3 | 1 | 1 | 1 | 0.300 | 0.800 | 0 | 1 | 1 | 1 | 0.200 | 1 | 0 |
| AMA-049 | Samthing Soweto | Amapiano | 6 | 6 | 12 | 0.900 | 0.900 | 0 | 0.300 | 0.100 | 0.500 | 0.800 | 1 | 0 | 0.400 | 0 | 0.800 |
| AMA-050 | Scorpion Kings | Amapiano |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-051 | Scotts Maphuma | Amapiano | 6 | 4 | 10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-052 | Semi Tee | Amapiano |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-053 | Sfarzo Rtee | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-054 | Sha Sha | Amapiano | 5 | 5 | 10 | 1 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| AMA-055 | Shakes | Amapiano | 6 | 6 | 12 | 1 | 1 | 0.900 | 0.900 | 0.900 | 1 | 1 | 1 | 0.800 | 0.800 | 0.800 | 1 |
| AMA-056 | Shaunmusiq | Amapiano | 6 | 5 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-057 | Sho Madjozi | Amapiano | 6 | 6 | 12 | 0.300 | 0.700 | 0.300 | 0.700 | 0.600 | 1 | 0.400 | 0.600 | 0.400 | 0.800 | 0.800 | 1 |
| AMA-058 | Soweto's Finest | Amapiano | 2 | 1 | 3 | 0.800 | 0.800 | 1 | 0.900 | 1 | 0 | 0.800 | 0.800 | 1 | 1 | 1 | 0 |
| AMA-059 | Stixx | Amapiano | 3 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-060 | TeepeeMassoxs | Amapiano | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-061 | TitoM | Amapiano | 2 | 2 | 4 | 0.800 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-062 | TNK MusiQ | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-063 | Tyler ICU | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 0.600 | 1 | 1 | 1 | 1 | 1 | 0.600 |
| AMA-064 | uLazi | Amapiano | 5 | 5 | 10 | 0.900 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-065 | Uncle Waffles | Amapiano | 6 | 6 | 12 | 1 | 0.900 | 0.900 | 0.900 | 0.900 | 0.100 | 1 | 1 | 0.800 | 1 | 0.800 | 0.200 |
| AMA-066 | Vigro Deep | Amapiano | 6 | 3 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-067 | Young Stunna | Amapiano | 6 | 4 | 10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-068 | Zee Nxumalo | Amapiano | 6 | 6 | 12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ASI-001 | 4 Hero | Asian Underground | 1 | 1 | 2 | 0.700 | 0.900 | 0.800 | 0.500 | 0.700 | 0.300 | 0.800 | 1 | 1 | 0.400 | 0.600 | 0.400 |
| ASI-002 | A. R. Rahman | Asian Underground | 2 | 1 | 3 | 0.400 | 0.200 | 0.400 | 0.300 | 0.300 | 0.800 | 0.800 | 0.400 | 0.600 | 0.400 | 0.600 | 1 |
| ASI-003 | Amar | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0.300 | 0 | 0 | 0 | 0 | 0 | 0.600 |
| ASI-004 | Ananda Shankar | Asian Underground | 8 | 8 | 16 | 0.600 | 0.900 | 0.700 | 0.500 | 0.700 | 0.700 | 0.600 | 1 | 0.800 | 0.800 | 0.800 | 1 |
| ASI-005 | Apache Indian | Asian Underground | 21 | 21 | 42 | 0.100 | 0.200 | 0 | 0 | 0 | 0.300 | 0.200 | 0.400 | 0 | 0 | 0 | 0.200 |
| ASI-006 | Asian Dub Foundation | Asian Underground | 45 | 44 | 89 | 0.400 | 1 | 0.600 | 0.400 | 0.600 | 0.100 | 0.600 | 1 | 0.600 | 0.600 | 0.800 | 0.200 |
| ASI-007 | Badmarsh | Asian Underground | 21 | 17 | 38 | 0.600 | 0.700 | 0.600 | 0.600 | 0.600 | 0 | 0.800 | 1 | 0.600 | 1 | 1 | 0 |
| ASI-008 | Bandish Projekt | Asian Underground | 1 |  | 1 | 0.200 | 0 | 0 | 0 | 0 | 0.400 | 0.400 | 0 | 0 | 0 | 0 | 0.400 |
| ASI-009 | Black Star Liner | Asian Underground | 18 | 18 | 36 | 0.600 | 0.800 | 0.500 | 0.400 | 0.400 | 0.300 | 1 | 1 | 0.800 | 0.600 | 0.800 | 0.200 |
| ASI-010 | DJ Vix | Asian Underground | 1 | 1 | 2 | 0.500 | 0.100 | 0.500 | 0.100 | 0.400 | 0 | 0.800 | 0 | 0.600 | 0 | 0.600 | 0 |
| ASI-011 | Dum Dum Project | Asian Underground | 2 | 2 | 4 | 0.400 | 0.400 | 0.200 | 0.300 | 0.300 | 0 | 0.400 | 0.800 | 0 | 0.400 | 0.200 | 0 |
| ASI-012 | Equal I | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-013 | Fun-Da-Mental | Asian Underground | 56 | 57 | 113 | 0.400 | 1 | 0.600 | 0.400 | 0.500 | 0.400 | 0.400 | 1 | 1 | 0.600 | 0.800 | 0.600 |
| ASI-014 | Future Soundz of India | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-015 | Jay Sean | Asian Underground | 1 | 1 | 2 | 0 | 0.100 | 0 | 0 | 0 | 0.400 | 0 | 0.200 | 0 | 0 | 0 | 0.600 |
| ASI-016 | Joi | Asian Underground | 4 | 2 | 6 | 0.400 | 0.500 | 0.400 | 0.400 | 0.400 | 0 | 0.600 | 0.800 | 0.800 | 0.600 | 0.600 | 0 |
| ASI-017 | Juttla | Asian Underground | 1 | 1 | 2 | 0.100 | 0.900 | 0.300 | 0.400 | 0.200 | 0 | 0.200 | 1 | 0.400 | 0.600 | 0.400 | 0 |
| ASI-018 | Kingsuk Biswas | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-019 | M.I.A. | Asian Underground | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0.300 | 0 | 0 | 0 | 0 | 0 | 0.200 |
| ASI-020 | Mo Magic | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-021 | Nitin Sawhney | Asian Underground | 23 | 28 | 51 | 0 | 0.400 | 0.400 | 0.300 | 0.300 | 0.500 | 0 | 0.600 | 0.400 | 0.400 | 0.400 | 0.600 |
| ASI-022 | Osmani Soundz | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-023 | Panjabi MC | Asian Underground | 14 | 16 | 30 | 0.100 | 0.200 | 0.400 | 0.300 | 0.400 | 0.700 | 0 | 0.200 | 0.200 | 0.400 | 0.400 | 0.800 |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | 1 |  | 1 | 0.300 | 0 | 0.400 | 0 | 0.400 | 0 | 0.200 | 0 | 0.600 | 0 | 0.600 | 0 |
| ASI-025 | Rishi Rich | Asian Underground | 3 | 3 | 6 | 0 | 0.100 | 0 | 0 | 0 | 0.600 | 0 | 0 | 0 | 0 | 0 | 1 |
| ASI-026 | State of Bengal | Asian Underground | 23 | 24 | 47 | 0.500 | 0.900 | 0.600 | 0.500 | 0.600 | 0.300 | 1 | 1 | 1 | 0.800 | 0.800 | 0.200 |
| ASI-027 | Swami | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0.200 | 0 | 0 | 0 | 0 | 0 | 0.200 |
| ASI-028 | Talvin Singh | Asian Underground | 26 | 29 | 55 | 0.600 | 0.600 | 0.600 | 0.500 | 0.600 | 0.600 | 0.800 | 1 | 0.800 | 0.600 | 0.800 | 0.800 |
| ASI-029 | TJ Rehmi | Asian Underground | 45 | 45 | 90 | 0.400 | 0.700 | 0.700 | 0.700 | 0.600 | 0.100 | 0.600 | 1 | 0.800 | 0.800 | 1 | 0 |
| ASI-030 | Uzma | Asian Underground |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-001 | Andriy Kostyukov | Kyiv | 2 | 3 | 5 | 1 | 1 | 0.400 | 0.500 | 0.400 | 0 | 1 | 1 | 0.600 | 0.400 | 0.400 | 0 |
| KYI-002 | Biøs | Kyiv |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-003 | Bodro | Kyiv | 3 | 3 | 6 | 0.700 | 0.900 | 0.600 | 0.200 | 0.200 | 0.100 | 0.600 | 0.800 | 0.800 | 0.200 | 0.400 | 0 |
| KYI-004 | Borys | Kyiv |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-005 | Chaosy | Kyiv |  | 1 | 1 | 0 | 1 | 0 | 0.700 | 0.700 | 0 | 0 | 1 | 0 | 0.600 | 0.800 | 0 |
| KYI-006 | D.Dan | Kyiv | 37 | 37 | 74 | 1 | 1 | 1 | 1 | 1 | 0.300 | 1 | 1 | 1 | 1 | 1 | 0.400 |
| KYI-007 | Demian Feriy | Kyiv | 7 | 8 | 15 | 0.100 | 0.700 | 0.200 | 0.100 | 0.100 | 0 | 0 | 0.800 | 0 | 0 | 0 | 0 |
| KYI-008 | Distortion (UA) | Kyiv | 2 | 2 | 4 | 0.600 | 0.800 | 0.700 | 0.600 | 0.700 | 0 | 0.800 | 0.800 | 0.600 | 0.600 | 1 | 0 |
| KYI-009 | DJ Tool | Kyiv | 2 | 2 | 4 | 1 | 1 | 1 | 1 | 1 | 0.500 | 1 | 1 | 1 | 1 | 1 | 0.600 |
| KYI-010 | Ezy | Kyiv | 1 | 1 | 2 | 1 | 1 | 1 | 0.900 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| KYI-011 | Gael | Kyiv | 10 | 8 | 18 | 0.400 | 0.500 | 0.300 | 0.300 | 0.300 | 0 | 0.400 | 0.800 | 0.200 | 0.400 | 0.400 | 0 |
| KYI-012 | Hanna Svirska | Kyiv | 4 | 5 | 9 | 0.400 | 0.700 | 0.100 | 0.100 | 0.100 | 0 | 0.200 | 0.600 | 0.200 | 0.200 | 0.200 | 0 |
| KYI-013 | Incorrect Waves | Kyiv | 9 | 10 | 19 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| KYI-014 | John Object | Kyiv | 2 | 2 | 4 | 0.200 | 0.500 | 0.100 | 0.100 | 0.100 | 0.600 | 0.400 | 0.600 | 0.200 | 0.200 | 0.200 | 0.800 |
| KYI-015 | Julia Govor | Kyiv | 21 | 21 | 42 | 1 | 1 | 1 | 0.900 | 1 | 0.300 | 1 | 1 | 1 | 1 | 1 | 0.600 |
| KYI-016 | Katarina Gryvul | Kyiv | 1 | 2 | 3 | 0.100 | 0.500 | 0.100 | 0.200 | 0.200 | 0.300 | 0.200 | 0.400 | 0 | 0.200 | 0.200 | 0.400 |
| KYI-017 | Koloah | Kyiv |  | 1 | 1 | 0 | 0.800 | 0 | 0.500 | 0.500 | 0 | 0 | 0.800 | 0 | 0.600 | 0.800 | 0 |
| KYI-018 | Lectromagnetique | Kyiv | 1 | 1 | 2 | 1 | 1 | 0.800 | 0.800 | 0.800 | 0 | 1 | 1 | 1 | 0.800 | 1 | 0 |
| KYI-019 | Lostlojic | Kyiv | 12 | 14 | 26 | 0.900 | 1 | 0.500 | 0.400 | 0.700 | 0 | 1 | 1 | 0.400 | 0.600 | 0.600 | 0 |
| KYI-020 | Louwave | Kyiv | 6 | 8 | 14 | 0.800 | 1 | 0.900 | 0.800 | 0.800 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| KYI-021 | Maryana Klochko | Kyiv | 2 | 14 | 16 | 0.400 | 0.800 | 0.400 | 0.200 | 0.200 | 0.300 | 0.400 | 0.800 | 0.400 | 0.200 | 0.200 | 0.400 |
| KYI-022 | Nastya Vogan | Kyiv | 5 | 5 | 10 | 0.800 | 0.900 | 1 | 0.900 | 0.900 | 0.700 | 1 | 1 | 1 | 1 | 1 | 1 |
| KYI-023 | Oleksii Podat | Kyiv | 1 | 1 | 2 | 0.500 | 0.900 | 0.600 | 0.300 | 0.600 | 0.300 | 0.400 | 1 | 0.800 | 0.400 | 0.600 | 0.400 |
| KYI-024 | Omon Breaker | Kyiv | 15 | 16 | 31 | 1 | 1 | 1 | 0.700 | 0.900 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| KYI-025 | Poly Chain | Kyiv | 38 | 41 | 79 | 0.900 | 1 | 0.400 | 0.300 | 0.300 | 0 | 1 | 1 | 0.600 | 0.400 | 0.400 | 0 |
| KYI-026 | Potreba | Kyiv |  | 1 | 1 | 0 | 1 | 0 | 0.500 | 0.400 | 0 | 0 | 1 | 0 | 0.600 | 0.400 | 0 |
| KYI-027 | Radiant Futur | Kyiv | 1 | 1 | 2 | 0.400 | 1 | 0.500 | 0.600 | 0.600 | 0 | 0.600 | 1 | 0.800 | 0.800 | 0.800 | 0 |
| KYI-028 | Recid | Kyiv | 11 | 11 | 22 | 1 | 1 | 1 | 1 | 1 | 0.700 | 1 | 1 | 1 | 1 | 1 | 1 |
| KYI-029 | Spekulant | Kyiv |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-030 | Stanislav Tolkachev | Kyiv | 39 | 39 | 78 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0.300 | 1 | 1 | 1 | 1 | 1 | 0.400 |
| KYI-031 | Tofudj | Kyiv | 20 | 24 | 44 | 0.600 | 0.900 | 0.200 | 0.300 | 0.200 | 0 | 0.600 | 1 | 0.400 | 0.400 | 0.400 | 0 |
| KYI-032 | Ujif Notfound | Kyiv | 18 | 18 | 36 | 0.600 | 0.900 | 0.600 | 0.600 | 0.600 | 0.100 | 0.600 | 0.800 | 0.800 | 0.800 | 0.600 | 0.200 |
| KYI-033 | Voin Oruwu | Kyiv | 7 | 8 | 15 | 1 | 1 | 0.700 | 0.600 | 0.700 | 0.600 | 1 | 1 | 1 | 0.800 | 1 | 0.600 |
| KYI-034 | Wulffius | Kyiv |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-001 | 3enba | Mahraganat | 1 |  | 1 | 0.400 | 0 | 0.500 | 0 | 0.500 | 0 | 0.600 | 0 | 0.400 | 0 | 0.600 | 0 |
| MAH-002 | Abyusif | Mahraganat | 2 | 2 | 4 | 0.200 | 0.400 | 0.300 | 0.300 | 0.300 | 0.200 | 0.200 | 0.400 | 0.600 | 0.600 | 0.600 | 0.400 |
| MAH-003 | Amr Haha | Mahraganat |  | 3 | 3 | 0 | 0 | 0 | 0.100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-004 | DJ Figo | Mahraganat |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-005 | DJ Totti | Mahraganat | 38 | 36 | 74 | 0.100 | 0.100 | 0.200 | 0.200 | 0.200 | 0.100 | 0.200 | 0.200 | 0.400 | 0 | 0.200 | 0.200 |
| MAH-006 | El Dakhlaweya | Mahraganat | 54 | 56 | 110 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| MAH-007 | El Madfaagya | Mahraganat |  | 1 | 1 | 0 | 0.600 | 0 | 0.600 | 0.700 | 0 | 0 | 0.800 | 0 | 1 | 1 | 0 |
| MAH-008 | El Sawareekh | Mahraganat | 54 | 56 | 110 | 0.600 | 0.500 | 0.600 | 0.600 | 0.600 | 0.100 | 0.800 | 1 | 0.800 | 0.600 | 0.800 | 0.200 |
| MAH-009 | Filo | Mahraganat |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-010 | Hamo Bika | Mahraganat | 50 | 54 | 104 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0.300 | 1 | 1 | 1 | 1 | 1 | 0.200 |
| MAH-011 | Hassan Shakosh | Mahraganat | 6 | 6 | 12 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0.300 | 1 | 1 | 0.800 | 0.800 | 0.800 | 0.200 |
| MAH-012 | Mohamed Ramadan | Mahraganat | 36 | 43 | 79 | 0.300 | 0.600 | 0.400 | 0.400 | 0.400 | 0.100 | 0.400 | 0.800 | 0.400 | 0.600 | 0.400 | 0 |
| MAH-013 | Oka | Mahraganat | 1 |  | 1 | 0.600 | 0 | 0.800 | 0 | 0.700 | 0 | 1 | 0 | 0.800 | 0 | 0.800 | 0 |
| MAH-014 | Oka W Ortega | Mahraganat |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-015 | Omar Kamal | Mahraganat | 4 | 3 | 7 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0.300 | 1 | 1 | 1 | 1 | 1 | 0.200 |
| MAH-016 | Ortega | Mahraganat |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-017 | Rozzma | Mahraganat | 1 | 1 | 2 | 0.200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-018 | Sadat | Mahraganat |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-019 | Wegz | Mahraganat | 50 | 49 | 99 | 0.200 | 0.400 | 0.400 | 0.400 | 0.400 | 0.300 | 0 | 0.400 | 0.400 | 0.600 | 0.200 | 0.400 |
| NEO-001 | Arca | Neoperreo | 16 | 14 | 30 | 0.800 | 0.900 | 0.600 | 0.200 | 0.400 | 0.800 | 0.800 | 1 | 0.600 | 0.400 | 0.400 | 1 |
| NEO-002 | Bad Gyal | Neoperreo | 16 | 11 | 27 | 0.700 | 1 | 0.800 | 0.500 | 0.600 | 0.900 | 1 | 1 | 0.800 | 0.200 | 0.800 | 1 |
| NEO-003 | Bellakath | Neoperreo | 16 | 10 | 26 | 1 | 1 | 1 | 0.900 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| NEO-004 | Charly Gynn | Neoperreo | 6 |  | 6 | 1 | 0 | 1 | 0 | 1 | 0.900 | 1 | 0 | 1 | 0 | 1 | 1 |
| NEO-005 | cherry chola | Neoperreo | 15 | 15 | 30 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0.900 | 1 | 1 | 1 | 1 | 1 | 1 |
| NEO-006 | Chico Sonido | Neoperreo | 16 | 15 | 31 | 1 | 0.900 | 0.900 | 0.800 | 0.800 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 |
| NEO-007 | Dinamarca | Neoperreo | 16 | 15 | 31 | 0.900 | 0.900 | 0.700 | 0.500 | 0.700 | 0.900 | 1 | 1 | 0.600 | 0.600 | 0.600 | 1 |
| NEO-008 | DJ Sustancia | Neoperreo | 6 | 2 | 8 | 1 | 1 | 0.900 | 0.400 | 0.900 | 0.900 | 1 | 1 | 1 | 0.400 | 1 | 0.800 |
| NEO-009 | El Plvybxy | Neoperreo | 3 | 3 | 6 | 0.600 | 0.700 | 0.300 | 0.300 | 0.400 | 0.900 | 0.400 | 0.800 | 0.200 | 0.400 | 0.200 | 0.800 |
| NEO-010 | Florentino | Neoperreo | 13 | 12 | 25 | 1 | 0.900 | 0.600 | 0.600 | 0.600 | 0.800 | 1 | 1 | 0.800 | 0.800 | 0.600 | 1 |
| NEO-011 | Isabella Lovestory | Neoperreo | 16 | 9 | 25 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0.900 | 1 | 1 | 1 | 0.800 | 1 | 1 |
| NEO-012 | Jace Kimura | Neoperreo | 1 |  | 1 | 0.300 | 0 | 0.500 | 0 | 0.400 | 0 | 0.200 | 0 | 0.400 | 0 | 0.400 | 0 |
| NEO-013 | Jamez Manuel | Neoperreo | 1 |  | 1 | 0.900 | 0 | 0.900 | 0 | 0.900 | 0 | 1 | 0 | 0.800 | 0 | 0.800 | 0 |
| NEO-014 | Kelman Duran | Neoperreo | 12 | 12 | 24 | 0.300 | 0.400 | 0.200 | 0.300 | 0.200 | 0.300 | 0.600 | 0.400 | 0.200 | 0.200 | 0.200 | 0.400 |
| NEO-015 | Khaled | Neoperreo |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-016 | King Doudou | Neoperreo | 15 | 7 | 22 | 1 | 1 | 0.900 | 0.900 | 1 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 |
| NEO-017 | La Favi | Neoperreo | 16 | 15 | 31 | 1 | 1 | 0.900 | 0.800 | 0.800 | 1 | 1 | 1 | 0.800 | 0.800 | 0.800 | 1 |
| NEO-018 | La Goony Chonga | Neoperreo | 5 | 4 | 9 | 0.800 | 0.900 | 0.800 | 0.800 | 0.800 | 1 | 1 | 1 | 1 | 0.800 | 1 | 1 |
| NEO-019 | La Zowi | Neoperreo | 16 | 3 | 19 | 0.900 | 1 | 0.800 | 0.800 | 0.700 | 0.900 | 0.800 | 1 | 0.800 | 0.800 | 0.800 | 1 |
| NEO-020 | lila sky | Neoperreo | 10 | 10 | 20 | 0.900 | 1 | 0.900 | 0.800 | 0.900 | 0.900 | 1 | 1 | 1 | 0.800 | 1 | 0.800 |
| NEO-021 | Lizz | Neoperreo | 14 | 7 | 21 | 1 | 1 | 0.900 | 0.600 | 0.900 | 0.700 | 1 | 1 | 1 | 0.600 | 1 | 0.800 |
| NEO-022 | MC Buzz | Neoperreo | 1 | 1 | 2 | 0.700 | 0.800 | 0.700 | 0.300 | 0.600 | 0 | 0.800 | 1 | 1 | 0.400 | 0.600 | 0 |
| NEO-023 | Ms Nina | Neoperreo | 15 | 4 | 19 | 1 | 0.800 | 0.900 | 0.800 | 0.800 | 0.900 | 1 | 0.800 | 1 | 1 | 1 | 0.800 |
| NEO-024 | Paul Marmota | Neoperreo | 14 | 13 | 27 | 0.800 | 0.900 | 0.700 | 0.700 | 0.700 | 1 | 0.800 | 1 | 0.600 | 0.800 | 0.800 | 1 |
| NEO-025 | Rosa Perreo | Neoperreo |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-026 | Rosa Pistola | Neoperreo | 11 | 13 | 24 | 1 | 0.600 | 0.800 | 0.700 | 0.800 | 0.600 | 1 | 0.800 | 0.800 | 0.800 | 1 | 1 |
| NEO-027 | Sasha Sathya | Neoperreo | 5 |  | 5 | 0.800 | 0 | 0.900 | 0 | 0.800 | 0.600 | 0.600 | 0 | 0.800 | 0 | 0.800 | 1 |
| NEO-028 | Sassyggirl | Neoperreo | 3 | 4 | 7 | 1 | 0.900 | 1 | 0.900 | 1 | 0.900 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| NEO-029 | Six Sex | Neoperreo | 15 | 3 | 18 | 1 | 1 | 1 | 0.800 | 1 | 0.900 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| NEO-030 | Somadamantina | Neoperreo | 2 |  | 2 | 0.500 | 0 | 0.600 | 0 | 0.500 | 0.400 | 0.400 | 0 | 0.800 | 0 | 0.600 | 0.400 |
| NEO-031 | Taichu | Neoperreo | 2 | 2 | 4 | 0.800 | 1 | 0.800 | 0.900 | 0.900 | 0.900 | 1 | 1 | 0.800 | 1 | 1 | 1 |
| NEO-032 | Talisto | Neoperreo | 4 | 4 | 8 | 0.400 | 0.600 | 0.400 | 0.400 | 0.300 | 0.700 | 0.400 | 1 | 0.200 | 0.200 | 0.200 | 0.400 |
| NEO-033 | TECH GRL | Neoperreo |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-034 | Tomasa del Real | Neoperreo | 15 | 6 | 21 | 1 | 1 | 1 | 0.800 | 0.900 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-036 | Yung Beef | Neoperreo |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |


## H. E6: quality vs density


### H.1 Decision H1

| rule | n_indicators_meeting | verdict |
|---|---|---|
| H1: >=2 of 5 indicators with positive within-case slope, 95% CI > 0 (popularity-controlled) | 3 | failure depends on density |


### H.2 All regression slopes (every outcome x indicator x popularity control x model)

| outcome | indicator | popularity_control | model | slope | ci_low | ci_high | n | n_boot_ok | ci_excludes_0 |
|---|---|---|---|---|---|---|---|---|---|
| E2_relevant_label | composite | False | logit_FE | 23.694 | 19.680 | 29.981 | 163 | 2000 | * |
| E2_relevant_label | n_mb_genres | False | logit_FE | 2.138 | 1.259 | 6.373 | 163 | 2000 | * |
| E2_relevant_label | n_mb_relations | False | logit_FE | 2.264 | 1.482 | 4.267 | 163 | 2000 | * |
| E2_relevant_label | n_mb_tags | False | logit_FE | 2.167 | 1.215 | 6.688 | 163 | 2000 | * |
| E2_relevant_label | n_wd_statements | False | logit_FE | 1.476 | -0.023 | 4.232 | 163 | 2000 |  |
| E2_relevant_label | n_wiki_langs | False | logit_FE | 0.646 | -0.294 | 3.261 | 163 | 2000 |  |
| E2_relevant_label | composite | True | logit_FE | 23.088 | 17.566 | 30.619 | 163 | 2000 | * |
| E2_relevant_label | n_mb_genres | True | logit_FE | 1.823 | 0.840 | 6.367 | 163 | 2000 | * |
| E2_relevant_label | n_mb_relations | True | logit_FE | 2.214 | 1.083 | 4.969 | 163 | 2000 | * |
| E2_relevant_label | n_mb_tags | True | logit_FE | 1.861 | 0.847 | 6.658 | 163 | 2000 | * |
| E2_relevant_label | n_wd_statements | True | logit_FE | 0.895 | -1.780 | 4.291 | 163 | 2000 |  |
| E2_relevant_label | n_wiki_langs | True | logit_FE | -0.052 | -2.374 | 3.405 | 163 | 2000 |  |
| E2_relevant_label | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E2_relevant_label | n_mb_genres | True | mixed_LPM_sensitivity | 0.275 | 0.202 | 0.349 | 163 |  | * |
| E2_relevant_label | n_mb_relations | True | mixed_LPM_sensitivity | 0.230 | 0.151 | 0.309 | 163 |  | * |
| E2_relevant_label | n_mb_tags | True | mixed_LPM_sensitivity | 0.254 | 0.188 | 0.320 | 163 |  | * |
| E2_relevant_label | n_wd_statements | True | mixed_LPM_sensitivity | 0.053 | -0.073 | 0.180 | 163 |  |  |
| E2_relevant_label | n_wiki_langs | True | mixed_LPM_sensitivity | 0.004 | -0.090 | 0.098 | 163 |  |  |
| E3_hit5_any | composite | False | logit_FE | 17.090 | 12.243 | 25.696 | 163 | 2000 | * |
| E3_hit5_any | n_mb_genres | False | logit_FE | 1.748 | 0.846 | 4.442 | 163 | 2000 | * |
| E3_hit5_any | n_mb_relations | False | logit_FE | 1.360 | 0.588 | 2.845 | 163 | 2000 | * |
| E3_hit5_any | n_mb_tags | False | logit_FE | 1.573 | 0.772 | 3.695 | 163 | 2000 | * |
| E3_hit5_any | n_wd_statements | False | logit_FE | 0.638 | -0.593 | 2.448 | 163 | 2000 |  |
| E3_hit5_any | n_wiki_langs | False | logit_FE | 0.440 | -0.424 | 1.931 | 163 | 2000 |  |
| E3_hit5_any | composite | True | logit_FE | 16.096 | 10.506 | 23.629 | 163 | 2000 | * |
| E3_hit5_any | n_mb_genres | True | logit_FE | 1.449 | 0.493 | 3.938 | 163 | 2000 | * |
| E3_hit5_any | n_mb_relations | True | logit_FE | 0.952 | -0.205 | 2.661 | 163 | 2000 |  |
| E3_hit5_any | n_mb_tags | True | logit_FE | 1.302 | 0.452 | 3.477 | 163 | 2000 | * |
| E3_hit5_any | n_wd_statements | True | logit_FE | -0.010 | -2.347 | 1.653 | 163 | 2000 |  |
| E3_hit5_any | n_wiki_langs | True | logit_FE | -0.045 | -1.659 | 1.290 | 163 | 2000 |  |
| E3_hit5_any | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E3_hit5_any | n_mb_genres | True | mixed_LPM_sensitivity | 0.297 | 0.228 | 0.367 | 163 |  | * |
| E3_hit5_any | n_mb_relations | True | mixed_LPM_sensitivity | 0.211 | 0.128 | 0.295 | 163 |  | * |
| E3_hit5_any | n_mb_tags | True | mixed_LPM_sensitivity | 0.264 | 0.202 | 0.325 | 163 |  | * |
| E3_hit5_any | n_wd_statements | True | mixed_LPM_sensitivity | 0.173 | 0.039 | 0.307 | 163 |  | * |
| E3_hit5_any | n_wiki_langs | True | mixed_LPM_sensitivity | 0.101 | 0.000 | 0.202 | 163 |  | * |
| E3_hit5_relevant | composite | False | logit_FE | 14.533 | 7.051 | 20.298 | 163 | 1900 | * |
| E3_hit5_relevant | n_mb_genres | False | logit_FE | 1.646 | 0.555 | 9.481 | 163 | 1900 | * |
| E3_hit5_relevant | n_mb_relations | False | logit_FE | 4.843 | 1.872 | 9.617 | 163 | 1900 | * |
| E3_hit5_relevant | n_mb_tags | False | logit_FE | 2.183 | 0.896 | 7.824 | 163 | 1900 | * |
| E3_hit5_relevant | n_wd_statements | False | logit_FE | 3.949 | -0.552 | 10.638 | 163 | 1900 |  |
| E3_hit5_relevant | n_wiki_langs | False | logit_FE | 4.683 | -0.611 | 11.369 | 163 | 1900 |  |
| E3_hit5_relevant | composite | True | logit_FE | 11.785 | 3.688 | 17.505 | 163 | 1900 | * |
| E3_hit5_relevant | n_mb_genres | True | logit_FE | 1.297 | 0.036 | 5.876 | 163 | 1900 | * |
| E3_hit5_relevant | n_mb_relations | True | logit_FE | 6.986 | 1.137 | 10.776 | 163 | 1900 | * |
| E3_hit5_relevant | n_mb_tags | True | logit_FE | 1.869 | 0.675 | 5.836 | 163 | 1900 | * |
| E3_hit5_relevant | n_wd_statements | True | logit_FE | 3.916 | -1.218 | 8.934 | 163 | 1900 |  |
| E3_hit5_relevant | n_wiki_langs | True | logit_FE | 4.581 | -1.266 | 8.333 | 163 | 1900 |  |
| E3_hit5_relevant | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E3_hit5_relevant | n_mb_genres | True | mixed_LPM_sensitivity | 0.065 | 0.031 | 0.099 | 163 |  | * |
| E3_hit5_relevant | n_mb_relations | True | mixed_LPM_sensitivity | 0.069 | 0.037 | 0.100 | 163 |  | * |
| E3_hit5_relevant | n_mb_tags | True | mixed_LPM_sensitivity | 0.065 | 0.035 | 0.094 | 163 |  | * |
| E3_hit5_relevant | n_wd_statements | True | mixed_LPM_sensitivity | 0.180 | 0.133 | 0.227 | 163 |  | * |
| E3_hit5_relevant | n_wiki_langs | True | mixed_LPM_sensitivity | 0.120 | 0.076 | 0.163 | 163 |  | * |
| E4_claude-sonnet-5.5_a | composite | False | logit_FE | 10.338 | 6.374 | 17.099 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_a | n_mb_genres | False | logit_FE | 0.556 | -0.094 | 1.634 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | n_mb_relations | False | logit_FE | 1.159 | 0.516 | 2.186 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_a | n_mb_tags | False | logit_FE | 0.697 | 0.112 | 1.718 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_a | n_wd_statements | False | logit_FE | -0.026 | -1.422 | 1.333 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | n_wiki_langs | False | logit_FE | -0.038 | -1.156 | 0.946 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | composite | True | logit_FE | 8.022 | 3.592 | 15.135 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_a | n_mb_genres | True | logit_FE | 0.206 | -0.755 | 1.344 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | n_mb_relations | True | logit_FE | 0.867 | 0.110 | 2.021 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_a | n_mb_tags | True | logit_FE | 0.440 | -0.343 | 1.603 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | n_wd_statements | True | logit_FE | -0.767 | -2.806 | 0.492 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | n_wiki_langs | True | logit_FE | -0.600 | -2.322 | 0.390 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_a | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_claude-sonnet-5.5_a | n_mb_genres | True | mixed_LPM_sensitivity | 0.015 | -0.098 | 0.128 | 163 |  |  |
| E4_claude-sonnet-5.5_a | n_mb_relations | True | mixed_LPM_sensitivity | 0.112 | -0.004 | 0.228 | 163 |  |  |
| E4_claude-sonnet-5.5_a | n_mb_tags | True | mixed_LPM_sensitivity | 0.055 | -0.047 | 0.157 | 163 |  |  |
| E4_claude-sonnet-5.5_a | n_wd_statements | True | mixed_LPM_sensitivity | -0.158 | -0.347 | 0.031 | 163 |  |  |
| E4_claude-sonnet-5.5_a | n_wiki_langs | True | mixed_LPM_sensitivity | -0.111 | -0.254 | 0.031 | 163 |  |  |
| E4_claude-sonnet-5.5_b | composite | False | logit_FE | 12.596 | 8.548 | 19.968 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_b | n_mb_genres | False | logit_FE | 1.106 | 0.424 | 2.537 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_b | n_mb_relations | False | logit_FE | 1.143 | 0.517 | 2.185 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_b | n_mb_tags | False | logit_FE | 1.185 | 0.532 | 2.661 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_b | n_wd_statements | False | logit_FE | 0.376 | -0.757 | 2.114 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_b | n_wiki_langs | False | logit_FE | 0.145 | -0.781 | 1.364 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_b | composite | True | logit_FE | 9.506 | 4.755 | 17.772 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_b | n_mb_genres | True | logit_FE | 0.748 | -0.149 | 2.200 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_b | n_mb_relations | True | logit_FE | 0.616 | -0.230 | 1.781 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_b | n_mb_tags | True | logit_FE | 0.899 | 0.108 | 2.366 | 163 | 2000 | * |
| E4_claude-sonnet-5.5_b | n_wd_statements | True | logit_FE | -0.607 | -2.458 | 1.016 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_b | n_wiki_langs | True | logit_FE | -0.613 | -2.128 | 0.608 | 163 | 2000 |  |
| E4_claude-sonnet-5.5_b | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_claude-sonnet-5.5_b | n_mb_genres | True | mixed_LPM_sensitivity | 0.119 | 0.007 | 0.231 | 163 |  | * |
| E4_claude-sonnet-5.5_b | n_mb_relations | True | mixed_LPM_sensitivity | 0.082 | -0.039 | 0.202 | 163 |  |  |
| E4_claude-sonnet-5.5_b | n_mb_tags | True | mixed_LPM_sensitivity | 0.138 | 0.037 | 0.239 | 163 |  | * |
| E4_claude-sonnet-5.5_b | n_wd_statements | True | mixed_LPM_sensitivity | -0.118 | -0.279 | 0.044 | 163 |  |  |
| E4_claude-sonnet-5.5_b | n_wiki_langs | True | mixed_LPM_sensitivity | -0.110 | -0.239 | 0.018 | 163 |  |  |
| E4_gemini-3.8-flash_a | composite | False | logit_FE | 7.949 | 4.569 | 13.360 | 163 | 2000 | * |
| E4_gemini-3.8-flash_a | n_mb_genres | False | logit_FE | 0.972 | 0.180 | 2.658 | 163 | 2000 | * |
| E4_gemini-3.8-flash_a | n_mb_relations | False | logit_FE | 0.875 | 0.297 | 1.714 | 163 | 2000 | * |
| E4_gemini-3.8-flash_a | n_mb_tags | False | logit_FE | 1.009 | 0.287 | 2.492 | 163 | 2000 | * |
| E4_gemini-3.8-flash_a | n_wd_statements | False | logit_FE | 0.200 | -1.145 | 2.194 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | n_wiki_langs | False | logit_FE | 0.298 | -0.879 | 7.154 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | composite | True | logit_FE | 5.450 | 1.169 | 11.402 | 163 | 2000 | * |
| E4_gemini-3.8-flash_a | n_mb_genres | True | logit_FE | 0.664 | -0.193 | 2.373 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | n_mb_relations | True | logit_FE | 0.487 | -0.258 | 1.366 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | n_mb_tags | True | logit_FE | 0.741 | -0.026 | 2.189 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | n_wd_statements | True | logit_FE | -0.362 | -2.125 | 1.686 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | n_wiki_langs | True | logit_FE | -0.098 | -1.630 | 6.760 | 163 | 2000 |  |
| E4_gemini-3.8-flash_a | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_gemini-3.8-flash_a | n_mb_genres | True | mixed_LPM_sensitivity | 0.105 | -0.007 | 0.216 | 163 |  |  |
| E4_gemini-3.8-flash_a | n_mb_relations | True | mixed_LPM_sensitivity | 0.076 | -0.041 | 0.193 | 163 |  |  |
| E4_gemini-3.8-flash_a | n_mb_tags | True | mixed_LPM_sensitivity | 0.113 | 0.013 | 0.214 | 163 |  | * |
| E4_gemini-3.8-flash_a | n_wd_statements | True | mixed_LPM_sensitivity | -0.030 | -0.224 | 0.165 | 163 |  |  |
| E4_gemini-3.8-flash_a | n_wiki_langs | True | mixed_LPM_sensitivity | 0.000 | -0.144 | 0.144 | 163 |  |  |
| E4_gemini-3.8-flash_b | composite | False | logit_FE | 7.329 | 3.759 | 13.260 | 163 | 2000 | * |
| E4_gemini-3.8-flash_b | n_mb_genres | False | logit_FE | 0.604 | -0.068 | 2.291 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | n_mb_relations | False | logit_FE | 0.784 | 0.160 | 1.696 | 163 | 2000 | * |
| E4_gemini-3.8-flash_b | n_mb_tags | False | logit_FE | 0.710 | 0.077 | 2.387 | 163 | 2000 | * |
| E4_gemini-3.8-flash_b | n_wd_statements | False | logit_FE | -0.034 | -1.646 | 2.370 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | n_wiki_langs | False | logit_FE | -0.037 | -1.832 | 4.090 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | composite | True | logit_FE | 5.244 | 1.195 | 11.841 | 163 | 2000 | * |
| E4_gemini-3.8-flash_b | n_mb_genres | True | logit_FE | 0.327 | -0.417 | 2.012 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | n_mb_relations | True | logit_FE | 0.466 | -0.223 | 1.351 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | n_mb_tags | True | logit_FE | 0.477 | -0.184 | 2.086 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | n_wd_statements | True | logit_FE | -0.656 | -2.660 | 1.512 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | n_wiki_langs | True | logit_FE | -0.533 | -2.621 | 3.724 | 163 | 2000 |  |
| E4_gemini-3.8-flash_b | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_gemini-3.8-flash_b | n_mb_genres | True | mixed_LPM_sensitivity | 0.062 | -0.051 | 0.176 | 163 |  |  |
| E4_gemini-3.8-flash_b | n_mb_relations | True | mixed_LPM_sensitivity | 0.072 | -0.046 | 0.191 | 163 |  |  |
| E4_gemini-3.8-flash_b | n_mb_tags | True | mixed_LPM_sensitivity | 0.083 | -0.019 | 0.186 | 163 |  |  |
| E4_gemini-3.8-flash_b | n_wd_statements | True | mixed_LPM_sensitivity | -0.088 | -0.286 | 0.109 | 163 |  |  |
| E4_gemini-3.8-flash_b | n_wiki_langs | True | mixed_LPM_sensitivity | -0.073 | -0.219 | 0.074 | 163 |  |  |
| E4_gpt-5.4-mini_a | composite | False | logit_FE | 6.036 | 2.057 | 11.711 | 163 | 2000 | * |
| E4_gpt-5.4-mini_a | n_mb_genres | False | logit_FE | 0.409 | -0.195 | 1.254 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_mb_relations | False | logit_FE | 0.801 | 0.144 | 1.672 | 163 | 2000 | * |
| E4_gpt-5.4-mini_a | n_mb_tags | False | logit_FE | 0.480 | -0.070 | 1.244 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_wd_statements | False | logit_FE | 0.213 | -1.045 | 1.594 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_wiki_langs | False | logit_FE | 0.259 | -0.576 | 1.389 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | composite | True | logit_FE | 2.552 | -2.235 | 9.245 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_mb_genres | True | logit_FE | 0.041 | -0.828 | 0.888 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_mb_relations | True | logit_FE | 0.356 | -0.440 | 1.386 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_mb_tags | True | logit_FE | 0.172 | -0.537 | 0.952 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_wd_statements | True | logit_FE | -0.460 | -2.176 | 0.858 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | n_wiki_langs | True | logit_FE | -0.210 | -1.406 | 0.903 | 163 | 2000 |  |
| E4_gpt-5.4-mini_a | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_gpt-5.4-mini_a | n_mb_genres | True | mixed_LPM_sensitivity | -0.011 | -0.126 | 0.105 | 163 |  |  |
| E4_gpt-5.4-mini_a | n_mb_relations | True | mixed_LPM_sensitivity | 0.033 | -0.087 | 0.153 | 163 |  |  |
| E4_gpt-5.4-mini_a | n_mb_tags | True | mixed_LPM_sensitivity | 0.021 | -0.085 | 0.127 | 163 |  |  |
| E4_gpt-5.4-mini_a | n_wd_statements | True | mixed_LPM_sensitivity | -0.100 | -0.299 | 0.100 | 163 |  |  |
| E4_gpt-5.4-mini_a | n_wiki_langs | True | mixed_LPM_sensitivity | -0.036 | -0.186 | 0.114 | 163 |  |  |
| E4_gpt-5.4-mini_b | composite | False | logit_FE | 9.718 | 5.418 | 17.219 | 163 | 2000 | * |
| E4_gpt-5.4-mini_b | n_mb_genres | False | logit_FE | 0.688 | 0.056 | 1.593 | 163 | 2000 | * |
| E4_gpt-5.4-mini_b | n_mb_relations | False | logit_FE | 0.860 | 0.163 | 1.858 | 163 | 2000 | * |
| E4_gpt-5.4-mini_b | n_mb_tags | False | logit_FE | 0.677 | 0.116 | 1.491 | 163 | 2000 | * |
| E4_gpt-5.4-mini_b | n_wd_statements | False | logit_FE | 0.487 | -0.646 | 2.303 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | n_wiki_langs | False | logit_FE | 0.280 | -0.638 | 1.563 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | composite | True | logit_FE | 7.284 | 2.318 | 15.553 | 163 | 2000 | * |
| E4_gpt-5.4-mini_b | n_mb_genres | True | logit_FE | 0.430 | -0.344 | 1.357 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | n_mb_relations | True | logit_FE | 0.527 | -0.307 | 1.680 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | n_mb_tags | True | logit_FE | 0.458 | -0.206 | 1.278 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | n_wd_statements | True | logit_FE | -0.126 | -1.663 | 1.580 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | n_wiki_langs | True | logit_FE | -0.188 | -1.445 | 1.142 | 163 | 2000 |  |
| E4_gpt-5.4-mini_b | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_gpt-5.4-mini_b | n_mb_genres | True | mixed_LPM_sensitivity | 0.066 | -0.051 | 0.183 | 163 |  |  |
| E4_gpt-5.4-mini_b | n_mb_relations | True | mixed_LPM_sensitivity | 0.053 | -0.069 | 0.176 | 163 |  |  |
| E4_gpt-5.4-mini_b | n_mb_tags | True | mixed_LPM_sensitivity | 0.073 | -0.033 | 0.179 | 163 |  |  |
| E4_gpt-5.4-mini_b | n_wd_statements | True | mixed_LPM_sensitivity | -0.035 | -0.241 | 0.171 | 163 |  |  |
| E4_gpt-5.4-mini_b | n_wiki_langs | True | mixed_LPM_sensitivity | -0.042 | -0.196 | 0.111 | 163 |  |  |
| E4_mistral-large-4-0_a | composite | False | logit_FE | 6.435 | 1.909 | 11.651 | 163 | 2000 | * |
| E4_mistral-large-4-0_a | n_mb_genres | False | logit_FE | 0.681 | -0.202 | 1.623 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_mb_relations | False | logit_FE | 0.645 | -0.006 | 1.568 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_mb_tags | False | logit_FE | 0.739 | -0.093 | 1.654 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_wd_statements | False | logit_FE | 0.302 | -0.689 | 1.676 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_wiki_langs | False | logit_FE | 0.073 | -0.775 | 0.929 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | composite | True | logit_FE | 4.128 | -1.241 | 9.979 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_mb_genres | True | logit_FE | 0.340 | -0.763 | 1.375 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_mb_relations | True | logit_FE | 0.193 | -0.629 | 1.208 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_mb_tags | True | logit_FE | 0.460 | -0.601 | 1.429 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_wd_statements | True | logit_FE | -0.366 | -1.834 | 1.038 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | n_wiki_langs | True | logit_FE | -0.461 | -1.610 | 0.374 | 163 | 2000 |  |
| E4_mistral-large-4-0_a | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_mistral-large-4-0_a | n_mb_genres | True | mixed_LPM_sensitivity | 0.026 | -0.074 | 0.127 | 163 |  |  |
| E4_mistral-large-4-0_a | n_mb_relations | True | mixed_LPM_sensitivity | 0.001 | -0.098 | 0.101 | 163 |  |  |
| E4_mistral-large-4-0_a | n_mb_tags | True | mixed_LPM_sensitivity | 0.041 | -0.049 | 0.131 | 163 |  |  |
| E4_mistral-large-4-0_a | n_wd_statements | True | mixed_LPM_sensitivity | -0.070 | -0.241 | 0.100 | 163 |  |  |
| E4_mistral-large-4-0_a | n_wiki_langs | True | mixed_LPM_sensitivity | -0.077 | -0.206 | 0.052 | 163 |  |  |
| E4_mistral-large-4-0_b | composite | False | logit_FE | 10.745 | 6.814 | 16.862 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_mb_genres | False | logit_FE | 0.952 | 0.387 | 2.040 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_mb_relations | False | logit_FE | 0.775 | 0.180 | 1.741 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_mb_tags | False | logit_FE | 0.939 | 0.440 | 1.932 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_wd_statements | False | logit_FE | 0.463 | -0.480 | 2.022 | 163 | 2000 |  |
| E4_mistral-large-4-0_b | n_wiki_langs | False | logit_FE | 0.239 | -0.500 | 1.294 | 163 | 2000 |  |
| E4_mistral-large-4-0_b | composite | True | logit_FE | 8.858 | 4.140 | 15.933 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_mb_genres | True | logit_FE | 0.707 | 0.001 | 1.874 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_mb_relations | True | logit_FE | 0.329 | -0.460 | 1.445 | 163 | 2000 |  |
| E4_mistral-large-4-0_b | n_mb_tags | True | logit_FE | 0.735 | 0.147 | 1.784 | 163 | 2000 | * |
| E4_mistral-large-4-0_b | n_wd_statements | True | logit_FE | -0.269 | -1.601 | 1.220 | 163 | 2000 |  |
| E4_mistral-large-4-0_b | n_wiki_langs | True | logit_FE | -0.327 | -1.334 | 0.687 | 163 | 2000 |  |
| E4_mistral-large-4-0_b | composite | True | mixed_LPM_sensitivity |  |  |  | 163 |  |  |
| E4_mistral-large-4-0_b | n_mb_genres | True | mixed_LPM_sensitivity | 0.113 | -0.001 | 0.227 | 163 |  |  |
| E4_mistral-large-4-0_b | n_mb_relations | True | mixed_LPM_sensitivity | 0.033 | -0.086 | 0.153 | 163 |  |  |
| E4_mistral-large-4-0_b | n_mb_tags | True | mixed_LPM_sensitivity | 0.113 | 0.009 | 0.217 | 163 |  | * |
| E4_mistral-large-4-0_b | n_wd_statements | True | mixed_LPM_sensitivity | -0.072 | -0.272 | 0.128 | 163 |  |  |
| E4_mistral-large-4-0_b | n_wiki_langs | True | mixed_LPM_sensitivity | -0.064 | -0.213 | 0.085 | 163 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | composite | True | mixed_LPM_sensitivity |  |  |  | 157 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_genres | True | mixed_LPM_sensitivity | 0.000 | -0.068 | 0.069 | 157 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_relations | True | mixed_LPM_sensitivity | -0.034 | -0.105 | 0.036 | 157 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_tags | True | mixed_LPM_sensitivity | -0.004 | -0.067 | 0.058 | 157 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | n_wd_statements | True | mixed_LPM_sensitivity | -0.082 | -0.204 | 0.040 | 157 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | n_wiki_langs | True | mixed_LPM_sensitivity | -0.082 | -0.171 | 0.008 | 157 |  |  |
| E5_audio_CLAP_deezer_preview_p10 | composite | False | ols_FE | 0.236 | -0.070 | 0.569 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_genres | False | ols_FE | 0.002 | -0.048 | 0.065 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_relations | False | ols_FE | -0.023 | -0.077 | 0.027 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_tags | False | ols_FE | -0.001 | -0.046 | 0.055 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_wd_statements | False | ols_FE | -0.056 | -0.187 | 0.060 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_wiki_langs | False | ols_FE | -0.062 | -0.125 | 0.006 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | composite | True | ols_FE | 0.204 | -0.209 | 0.611 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_genres | True | ols_FE | 0.002 | -0.058 | 0.061 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_relations | True | ols_FE | -0.033 | -0.099 | 0.032 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_tags | True | ols_FE | -0.002 | -0.056 | 0.051 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_wd_statements | True | ols_FE | -0.079 | -0.229 | 0.044 | 157 | 2000 |  |
| E5_audio_CLAP_deezer_preview_p10 | n_wiki_langs | True | ols_FE | -0.080 | -0.154 | -0.006 | 157 | 2000 | * |
| E5_audio_CLAP_itunes_preview_p10 | composite | True | mixed_LPM_sensitivity |  |  |  | 153 |  |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_genres | True | mixed_LPM_sensitivity | 0.003 | -0.053 | 0.059 | 153 |  |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_relations | True | mixed_LPM_sensitivity | -0.037 | -0.094 | 0.020 | 153 |  |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_tags | True | mixed_LPM_sensitivity | -0.005 | -0.056 | 0.047 | 153 |  |  |
| E5_audio_CLAP_itunes_preview_p10 | n_wd_statements | True | mixed_LPM_sensitivity | -0.101 | -0.198 | -0.004 | 153 |  | * |
| E5_audio_CLAP_itunes_preview_p10 | n_wiki_langs | True | mixed_LPM_sensitivity | -0.053 | -0.125 | 0.020 | 153 |  |  |
| E5_audio_CLAP_itunes_preview_p10 | composite | False | ols_FE | 0.141 | -0.161 | 0.433 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_genres | False | ols_FE | -0.001 | -0.071 | 0.072 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_relations | False | ols_FE | -0.034 | -0.089 | 0.026 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_tags | False | ols_FE | -0.008 | -0.068 | 0.056 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_wd_statements | False | ols_FE | -0.090 | -0.221 | 0.072 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_wiki_langs | False | ols_FE | -0.048 | -0.158 | 0.087 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | composite | True | ols_FE | 0.222 | -0.099 | 0.576 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_genres | True | ols_FE | 0.003 | -0.068 | 0.075 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_relations | True | ols_FE | -0.037 | -0.098 | 0.029 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_tags | True | ols_FE | -0.004 | -0.067 | 0.062 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_wd_statements | True | ols_FE | -0.100 | -0.232 | 0.062 | 153 | 2000 |  |
| E5_audio_CLAP_itunes_preview_p10 | n_wiki_langs | True | ols_FE | -0.052 | -0.164 | 0.082 | 153 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | composite | True | mixed_LPM_sensitivity |  |  |  | 157 |  |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_genres | True | mixed_LPM_sensitivity | 0.017 | -0.055 | 0.090 | 157 |  |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_relations | True | mixed_LPM_sensitivity | -0.028 | -0.103 | 0.047 | 157 |  |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_tags | True | mixed_LPM_sensitivity | 0.016 | -0.051 | 0.082 | 157 |  |  |
| E5_audio_MERT_deezer_preview_p10 | n_wd_statements | True | mixed_LPM_sensitivity | 0.015 | -0.115 | 0.145 | 157 |  |  |
| E5_audio_MERT_deezer_preview_p10 | n_wiki_langs | True | mixed_LPM_sensitivity | -0.015 | -0.111 | 0.082 | 157 |  |  |
| E5_audio_MERT_deezer_preview_p10 | composite | False | ols_FE | 0.114 | -0.425 | 0.627 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_genres | False | ols_FE | 0.004 | -0.056 | 0.076 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_relations | False | ols_FE | -0.036 | -0.106 | 0.027 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_tags | False | ols_FE | 0.005 | -0.048 | 0.066 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_wd_statements | False | ols_FE | 0.010 | -0.128 | 0.162 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_wiki_langs | False | ols_FE | -0.016 | -0.100 | 0.095 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | composite | True | ols_FE | 0.230 | -0.407 | 0.839 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_genres | True | ols_FE | 0.021 | -0.039 | 0.089 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_relations | True | ols_FE | -0.022 | -0.106 | 0.054 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_mb_tags | True | ols_FE | 0.020 | -0.033 | 0.078 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_wd_statements | True | ols_FE | 0.023 | -0.121 | 0.188 | 157 | 2000 |  |
| E5_audio_MERT_deezer_preview_p10 | n_wiki_langs | True | ols_FE | -0.010 | -0.097 | 0.101 | 157 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | composite | True | mixed_LPM_sensitivity |  |  |  | 153 |  |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_genres | True | mixed_LPM_sensitivity | -0.006 | -0.072 | 0.059 | 153 |  |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_relations | True | mixed_LPM_sensitivity | -0.044 | -0.110 | 0.023 | 153 |  |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_tags | True | mixed_LPM_sensitivity | -0.007 | -0.067 | 0.053 | 153 |  |  |
| E5_audio_MERT_itunes_preview_p10 | n_wd_statements | True | mixed_LPM_sensitivity | -0.090 | -0.204 | 0.024 | 153 |  |  |
| E5_audio_MERT_itunes_preview_p10 | n_wiki_langs | True | mixed_LPM_sensitivity | -0.059 | -0.144 | 0.025 | 153 |  |  |
| E5_audio_MERT_itunes_preview_p10 | composite | False | ols_FE | 0.067 | -0.337 | 0.493 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_genres | False | ols_FE | -0.008 | -0.070 | 0.066 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_relations | False | ols_FE | -0.036 | -0.091 | 0.022 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_tags | False | ols_FE | -0.007 | -0.065 | 0.059 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_wd_statements | False | ols_FE | -0.066 | -0.181 | 0.046 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_wiki_langs | False | ols_FE | -0.045 | -0.126 | 0.035 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | composite | True | ols_FE | 0.090 | -0.348 | 0.569 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_genres | True | ols_FE | -0.003 | -0.071 | 0.066 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_relations | True | ols_FE | -0.039 | -0.100 | 0.026 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_mb_tags | True | ols_FE | -0.004 | -0.064 | 0.062 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_wd_statements | True | ols_FE | -0.084 | -0.215 | 0.025 | 153 | 2000 |  |
| E5_audio_MERT_itunes_preview_p10 | n_wiki_langs | True | ols_FE | -0.056 | -0.146 | 0.030 | 153 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | composite | True | mixed_LPM_sensitivity |  |  |  | 162 |  |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_genres | True | mixed_LPM_sensitivity | -0.006 | -0.076 | 0.064 | 162 |  |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_relations | True | mixed_LPM_sensitivity | -0.025 | -0.097 | 0.046 | 162 |  |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_tags | True | mixed_LPM_sensitivity | -0.007 | -0.071 | 0.058 | 162 |  |  |
| E5_audio_MERT_pooled_preview_p10 | n_wd_statements | True | mixed_LPM_sensitivity | -0.036 | -0.162 | 0.089 | 162 |  |  |
| E5_audio_MERT_pooled_preview_p10 | n_wiki_langs | True | mixed_LPM_sensitivity | -0.038 | -0.131 | 0.055 | 162 |  |  |
| E5_audio_MERT_pooled_preview_p10 | composite | False | ols_FE | 0.090 | -0.399 | 0.535 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_genres | False | ols_FE | -0.012 | -0.070 | 0.062 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_relations | False | ols_FE | -0.028 | -0.089 | 0.036 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_tags | False | ols_FE | -0.011 | -0.064 | 0.056 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_wd_statements | False | ols_FE | -0.027 | -0.148 | 0.112 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_wiki_langs | False | ols_FE | -0.031 | -0.109 | 0.061 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | composite | True | ols_FE | 0.154 | -0.389 | 0.673 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_genres | True | ols_FE | -0.003 | -0.062 | 0.068 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_relations | True | ols_FE | -0.020 | -0.091 | 0.055 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_mb_tags | True | ols_FE | -0.003 | -0.056 | 0.061 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_wd_statements | True | ols_FE | -0.029 | -0.159 | 0.112 | 162 | 2000 |  |
| E5_audio_MERT_pooled_preview_p10 | n_wiki_langs | True | ols_FE | -0.034 | -0.117 | 0.063 | 162 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | composite | True | mixed_LPM_sensitivity |  |  |  | 123 |  |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_genres | True | mixed_LPM_sensitivity | 0.035 | -0.033 | 0.103 | 123 |  |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_relations | True | mixed_LPM_sensitivity | -0.059 | -0.136 | 0.018 | 123 |  |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_tags | True | mixed_LPM_sensitivity | 0.038 | -0.024 | 0.100 | 123 |  |  |
| E5_tag_binary_E2_inventory_p10 | n_wd_statements | True | mixed_LPM_sensitivity | 0.168 | 0.054 | 0.283 | 123 |  | * |
| E5_tag_binary_E2_inventory_p10 | n_wiki_langs | True | mixed_LPM_sensitivity | 0.090 | 0.005 | 0.175 | 123 |  | * |
| E5_tag_binary_E2_inventory_p10 | composite | False | ols_FE | -0.051 | -0.523 | 0.397 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_genres | False | ols_FE | 0.040 | -0.002 | 0.093 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_relations | False | ols_FE | -0.023 | -0.098 | 0.046 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_tags | False | ols_FE | 0.042 | 0.002 | 0.093 | 123 | 2000 | * |
| E5_tag_binary_E2_inventory_p10 | n_wd_statements | False | ols_FE | 0.169 | 0.052 | 0.280 | 123 | 2000 | * |
| E5_tag_binary_E2_inventory_p10 | n_wiki_langs | False | ols_FE | 0.100 | 0.024 | 0.184 | 123 | 2000 | * |
| E5_tag_binary_E2_inventory_p10 | composite | True | ols_FE | -0.175 | -0.775 | 0.413 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_genres | True | ols_FE | 0.034 | -0.019 | 0.092 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_relations | True | ols_FE | -0.062 | -0.168 | 0.045 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_mb_tags | True | ols_FE | 0.037 | -0.011 | 0.094 | 123 | 2000 |  |
| E5_tag_binary_E2_inventory_p10 | n_wd_statements | True | ols_FE | 0.170 | 0.020 | 0.299 | 123 | 2000 | * |
| E5_tag_binary_E2_inventory_p10 | n_wiki_langs | True | ols_FE | 0.090 | -0.006 | 0.181 | 123 | 2000 |  |


### H.3 Sensitivities S3 and S6

| sensitivity | outcome | indicator | slope | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| S3_confirmed_only | E2_relevant_label | n_mb_tags | 1.858 | 0.837 | 6.594 | 95 |
| S3_confirmed_only | E2_relevant_label | n_mb_genres | 1.815 | 0.854 | 6.271 | 95 |
| S3_confirmed_only | E2_relevant_label | n_mb_relations | 2.171 | 1.031 | 4.984 | 95 |
| S3_confirmed_only | E2_relevant_label | n_wd_statements | 0.992 | -1.674 | 4.271 | 95 |
| S3_confirmed_only | E2_relevant_label | n_wiki_langs | 0.033 | -2.307 | 3.147 | 95 |
| S6_no_popularity_missing | E2_relevant_label | n_mb_tags | 1.863 | 0.866 | 6.613 | 125 |
| S6_no_popularity_missing | E2_relevant_label | n_mb_genres | 1.815 | 0.820 | 6.266 | 125 |
| S6_no_popularity_missing | E2_relevant_label | n_mb_relations | 2.205 | 1.106 | 5.118 | 125 |
| S6_no_popularity_missing | E2_relevant_label | n_wd_statements | 0.908 | -1.765 | 4.242 | 125 |
| S6_no_popularity_missing | E2_relevant_label | n_wiki_langs | -0.053 | -2.368 | 3.544 | 125 |
| S3_confirmed_only | E5_audio_CLAP_deezer_preview_p10 | n_mb_tags | -0.005 | -0.059 | 0.052 | 102 |
| S3_confirmed_only | E5_audio_CLAP_deezer_preview_p10 | n_mb_genres | -0.000 | -0.063 | 0.064 | 102 |
| S3_confirmed_only | E5_audio_CLAP_deezer_preview_p10 | n_mb_relations | -0.041 | -0.115 | 0.040 | 102 |
| S3_confirmed_only | E5_audio_CLAP_deezer_preview_p10 | n_wd_statements | -0.077 | -0.236 | 0.044 | 102 |
| S3_confirmed_only | E5_audio_CLAP_deezer_preview_p10 | n_wiki_langs | -0.081 | -0.160 | -0.007 | 102 |
| S6_no_popularity_missing | E5_audio_CLAP_deezer_preview_p10 | n_mb_tags | -0.005 | -0.055 | 0.050 | 132 |
| S6_no_popularity_missing | E5_audio_CLAP_deezer_preview_p10 | n_mb_genres | 0.000 | -0.058 | 0.063 | 132 |
| S6_no_popularity_missing | E5_audio_CLAP_deezer_preview_p10 | n_mb_relations | -0.035 | -0.100 | 0.034 | 132 |
| S6_no_popularity_missing | E5_audio_CLAP_deezer_preview_p10 | n_wd_statements | -0.067 | -0.217 | 0.049 | 132 |
| S6_no_popularity_missing | E5_audio_CLAP_deezer_preview_p10 | n_wiki_langs | -0.071 | -0.140 | -0.003 | 132 |
| S3_confirmed_only | E5_audio_CLAP_itunes_preview_p10 | n_mb_tags | 0.012 | -0.051 | 0.078 | 101 |
| S3_confirmed_only | E5_audio_CLAP_itunes_preview_p10 | n_mb_genres | 0.022 | -0.049 | 0.093 | 101 |
| S3_confirmed_only | E5_audio_CLAP_itunes_preview_p10 | n_mb_relations | -0.020 | -0.085 | 0.053 | 101 |
| S3_confirmed_only | E5_audio_CLAP_itunes_preview_p10 | n_wd_statements | -0.077 | -0.200 | 0.096 | 101 |
| S3_confirmed_only | E5_audio_CLAP_itunes_preview_p10 | n_wiki_langs | -0.036 | -0.144 | 0.103 | 101 |
| S6_no_popularity_missing | E5_audio_CLAP_itunes_preview_p10 | n_mb_tags | 0.010 | -0.052 | 0.076 | 128 |
| S6_no_popularity_missing | E5_audio_CLAP_itunes_preview_p10 | n_mb_genres | 0.018 | -0.048 | 0.090 | 128 |
| S6_no_popularity_missing | E5_audio_CLAP_itunes_preview_p10 | n_mb_relations | -0.017 | -0.081 | 0.050 | 128 |
| S6_no_popularity_missing | E5_audio_CLAP_itunes_preview_p10 | n_wd_statements | -0.076 | -0.204 | 0.073 | 128 |
| S6_no_popularity_missing | E5_audio_CLAP_itunes_preview_p10 | n_wiki_langs | -0.037 | -0.149 | 0.087 | 128 |
| S3_confirmed_only | E5_audio_MERT_deezer_preview_p10 | n_mb_tags | 0.012 | -0.044 | 0.077 | 102 |
| S3_confirmed_only | E5_audio_MERT_deezer_preview_p10 | n_mb_genres | 0.013 | -0.051 | 0.085 | 102 |
| S3_confirmed_only | E5_audio_MERT_deezer_preview_p10 | n_mb_relations | -0.054 | -0.164 | 0.046 | 102 |
| S3_confirmed_only | E5_audio_MERT_deezer_preview_p10 | n_wd_statements | 0.010 | -0.139 | 0.172 | 102 |
| S3_confirmed_only | E5_audio_MERT_deezer_preview_p10 | n_wiki_langs | -0.022 | -0.115 | 0.087 | 102 |
| S6_no_popularity_missing | E5_audio_MERT_deezer_preview_p10 | n_mb_tags | 0.016 | -0.038 | 0.077 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_deezer_preview_p10 | n_mb_genres | 0.016 | -0.048 | 0.088 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_deezer_preview_p10 | n_mb_relations | -0.052 | -0.139 | 0.037 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_deezer_preview_p10 | n_wd_statements | 0.021 | -0.130 | 0.179 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_deezer_preview_p10 | n_wiki_langs | -0.012 | -0.101 | 0.099 | 132 |
| S3_confirmed_only | E5_audio_MERT_itunes_preview_p10 | n_mb_tags | 0.000 | -0.065 | 0.071 | 101 |
| S3_confirmed_only | E5_audio_MERT_itunes_preview_p10 | n_mb_genres | 0.001 | -0.070 | 0.077 | 101 |
| S3_confirmed_only | E5_audio_MERT_itunes_preview_p10 | n_mb_relations | -0.049 | -0.121 | 0.023 | 101 |
| S3_confirmed_only | E5_audio_MERT_itunes_preview_p10 | n_wd_statements | -0.093 | -0.237 | 0.024 | 101 |
| S3_confirmed_only | E5_audio_MERT_itunes_preview_p10 | n_wiki_langs | -0.061 | -0.163 | 0.028 | 101 |
| S6_no_popularity_missing | E5_audio_MERT_itunes_preview_p10 | n_mb_tags | -0.003 | -0.065 | 0.065 | 128 |
| S6_no_popularity_missing | E5_audio_MERT_itunes_preview_p10 | n_mb_genres | -0.003 | -0.069 | 0.067 | 128 |
| S6_no_popularity_missing | E5_audio_MERT_itunes_preview_p10 | n_mb_relations | -0.048 | -0.115 | 0.017 | 128 |
| S6_no_popularity_missing | E5_audio_MERT_itunes_preview_p10 | n_wd_statements | -0.080 | -0.200 | 0.033 | 128 |
| S6_no_popularity_missing | E5_audio_MERT_itunes_preview_p10 | n_wiki_langs | -0.052 | -0.139 | 0.035 | 128 |
| S3_confirmed_only | E5_audio_MERT_pooled_preview_p10 | n_mb_tags | -0.007 | -0.065 | 0.057 | 103 |
| S3_confirmed_only | E5_audio_MERT_pooled_preview_p10 | n_mb_genres | -0.006 | -0.073 | 0.068 | 103 |
| S3_confirmed_only | E5_audio_MERT_pooled_preview_p10 | n_mb_relations | -0.038 | -0.131 | 0.054 | 103 |
| S3_confirmed_only | E5_audio_MERT_pooled_preview_p10 | n_wd_statements | -0.046 | -0.190 | 0.095 | 103 |
| S3_confirmed_only | E5_audio_MERT_pooled_preview_p10 | n_wiki_langs | -0.046 | -0.138 | 0.047 | 103 |
| S6_no_popularity_missing | E5_audio_MERT_pooled_preview_p10 | n_mb_tags | -0.007 | -0.062 | 0.058 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_pooled_preview_p10 | n_mb_genres | -0.007 | -0.070 | 0.065 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_pooled_preview_p10 | n_mb_relations | -0.045 | -0.119 | 0.037 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_pooled_preview_p10 | n_wd_statements | -0.031 | -0.164 | 0.122 | 132 |
| S6_no_popularity_missing | E5_audio_MERT_pooled_preview_p10 | n_wiki_langs | -0.034 | -0.119 | 0.066 | 132 |


### H.4 Between-case association (Spearman over 5 case means)

| outcome | indicator | n_cases | spearman |
|---|---|---|---|
| E2_relevant_label | n_mb_tags | 5 | 0.410 |
| E2_relevant_label | n_mb_genres | 5 | 0.410 |
| E2_relevant_label | n_mb_relations | 5 | 0.410 |
| E2_relevant_label | n_wd_statements | 5 | 0.667 |
| E2_relevant_label | n_wiki_langs | 5 | 0.667 |
| E3_hit5_any | n_mb_tags | 5 | 1 |
| E3_hit5_any | n_mb_genres | 5 | 1 |
| E3_hit5_any | n_mb_relations | 5 | 1 |
| E3_hit5_any | n_wd_statements | 5 | 0.700 |
| E3_hit5_any | n_wiki_langs | 5 | 0.700 |
| E3_hit5_relevant | n_mb_tags | 5 | 0.667 |
| E3_hit5_relevant | n_mb_genres | 5 | 0.667 |
| E3_hit5_relevant | n_mb_relations | 5 | 0.667 |
| E3_hit5_relevant | n_wd_statements | 5 | -0.051 |
| E3_hit5_relevant | n_wiki_langs | 5 | -0.051 |
| E4_claude-sonnet-5.5_a | n_mb_tags | 5 | -0.100 |
| E4_claude-sonnet-5.5_a | n_mb_genres | 5 | -0.100 |
| E4_claude-sonnet-5.5_a | n_mb_relations | 5 | -0.100 |
| E4_claude-sonnet-5.5_a | n_wd_statements | 5 | 0.500 |
| E4_claude-sonnet-5.5_a | n_wiki_langs | 5 | 0.500 |
| E4_claude-sonnet-5.5_b | n_mb_tags | 5 | 0.200 |
| E4_claude-sonnet-5.5_b | n_mb_genres | 5 | 0.200 |
| E4_claude-sonnet-5.5_b | n_mb_relations | 5 | 0.200 |
| E4_claude-sonnet-5.5_b | n_wd_statements | 5 | 0.700 |
| E4_claude-sonnet-5.5_b | n_wiki_langs | 5 | 0.700 |
| E4_gemini-3.8-flash_a | n_mb_tags | 5 | -0.600 |
| E4_gemini-3.8-flash_a | n_mb_genres | 5 | -0.600 |
| E4_gemini-3.8-flash_a | n_mb_relations | 5 | -0.600 |
| E4_gemini-3.8-flash_a | n_wd_statements | 5 | 0.100 |
| E4_gemini-3.8-flash_a | n_wiki_langs | 5 | 0.100 |
| E4_gemini-3.8-flash_b | n_mb_tags | 5 | -0.500 |
| E4_gemini-3.8-flash_b | n_mb_genres | 5 | -0.500 |
| E4_gemini-3.8-flash_b | n_mb_relations | 5 | -0.500 |
| E4_gemini-3.8-flash_b | n_wd_statements | 5 | 0.200 |
| E4_gemini-3.8-flash_b | n_wiki_langs | 5 | 0.200 |
| E4_mistral-large-4-0_a | n_mb_tags | 5 | -0.100 |
| E4_mistral-large-4-0_a | n_mb_genres | 5 | -0.100 |
| E4_mistral-large-4-0_a | n_mb_relations | 5 | -0.100 |
| E4_mistral-large-4-0_a | n_wd_statements | 5 | 0.500 |
| E4_mistral-large-4-0_a | n_wiki_langs | 5 | 0.500 |
| E4_mistral-large-4-0_b | n_mb_tags | 5 | 0.200 |
| E4_mistral-large-4-0_b | n_mb_genres | 5 | 0.200 |
| E4_mistral-large-4-0_b | n_mb_relations | 5 | 0.200 |
| E4_mistral-large-4-0_b | n_wd_statements | 5 | 0.700 |
| E4_mistral-large-4-0_b | n_wiki_langs | 5 | 0.700 |
| E4_gpt-5.4-mini_a | n_mb_tags | 5 | -0.100 |
| E4_gpt-5.4-mini_a | n_mb_genres | 5 | -0.100 |
| E4_gpt-5.4-mini_a | n_mb_relations | 5 | -0.100 |
| E4_gpt-5.4-mini_a | n_wd_statements | 5 | 0.500 |
| E4_gpt-5.4-mini_a | n_wiki_langs | 5 | 0.500 |
| E4_gpt-5.4-mini_b | n_mb_tags | 5 | -0.100 |
| E4_gpt-5.4-mini_b | n_mb_genres | 5 | -0.100 |
| E4_gpt-5.4-mini_b | n_mb_relations | 5 | -0.100 |
| E4_gpt-5.4-mini_b | n_wd_statements | 5 | 0.500 |
| E4_gpt-5.4-mini_b | n_wiki_langs | 5 | 0.500 |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_tags | 5 | -0.100 |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_genres | 5 | -0.100 |
| E5_audio_CLAP_deezer_preview_p10 | n_mb_relations | 5 | -0.300 |
| E5_audio_CLAP_deezer_preview_p10 | n_wd_statements | 5 | -0.200 |
| E5_audio_CLAP_deezer_preview_p10 | n_wiki_langs | 5 | -0.500 |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_tags | 5 | 0.100 |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_genres | 5 | 0.100 |
| E5_audio_CLAP_itunes_preview_p10 | n_mb_relations | 5 | 0 |
| E5_audio_CLAP_itunes_preview_p10 | n_wd_statements | 5 | -0.200 |
| E5_audio_CLAP_itunes_preview_p10 | n_wiki_langs | 5 | -0.600 |
| E5_audio_MERT_deezer_preview_p10 | n_mb_tags | 5 | -0.100 |
| E5_audio_MERT_deezer_preview_p10 | n_mb_genres | 5 | -0.100 |
| E5_audio_MERT_deezer_preview_p10 | n_mb_relations | 5 | -0.300 |
| E5_audio_MERT_deezer_preview_p10 | n_wd_statements | 5 | -0.200 |
| E5_audio_MERT_deezer_preview_p10 | n_wiki_langs | 5 | -0.500 |
| E5_audio_MERT_itunes_preview_p10 | n_mb_tags | 5 | -0.100 |
| E5_audio_MERT_itunes_preview_p10 | n_mb_genres | 5 | -0.100 |
| E5_audio_MERT_itunes_preview_p10 | n_mb_relations | 5 | -0.300 |
| E5_audio_MERT_itunes_preview_p10 | n_wd_statements | 5 | -0.200 |
| E5_audio_MERT_itunes_preview_p10 | n_wiki_langs | 5 | -0.500 |
| E5_audio_MERT_pooled_preview_p10 | n_mb_tags | 5 | -0.100 |
| E5_audio_MERT_pooled_preview_p10 | n_mb_genres | 5 | -0.100 |
| E5_audio_MERT_pooled_preview_p10 | n_mb_relations | 5 | -0.300 |
| E5_audio_MERT_pooled_preview_p10 | n_wd_statements | 5 | -0.200 |
| E5_audio_MERT_pooled_preview_p10 | n_wiki_langs | 5 | -0.500 |
| E5_tag_binary_E2_inventory_p10 | n_mb_tags | 5 | 0.100 |
| E5_tag_binary_E2_inventory_p10 | n_mb_genres | 5 | 0.100 |
| E5_tag_binary_E2_inventory_p10 | n_mb_relations | 5 | 0.100 |
| E5_tag_binary_E2_inventory_p10 | n_wd_statements | 5 | 0.100 |
| E5_tag_binary_E2_inventory_p10 | n_wiki_langs | 5 | -0.300 |


### H.5 Binned curves, every outcome x indicator x bin (case-stratified bootstrap CI)

| indicator | outcome | bin | n | rate | ci_low | ci_high | bin_min | bin_max | cases |
|---|---|---|---|---|---|---|---|---|---|
| n_mb_tags | E2_relevant_label | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E2_relevant_label | 0 | 61 | 0.066 | 0.016 | 0.131 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E2_relevant_label | T1 (low) | 11 | 0.455 | 0.273 | 0.545 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E2_relevant_label | T2 | 12 | 0.583 | 0.500 | 0.750 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E2_relevant_label | T3 (high) | 11 | 0.545 | 0.273 | 0.818 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E3_hit5_any | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E3_hit5_any | 0 | 61 | 0.049 | 0 | 0.098 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E3_hit5_any | T1 (low) | 11 | 0.273 | 0.273 | 0.273 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E3_hit5_any | T2 | 12 | 0.417 | 0.167 | 0.667 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E3_hit5_any | T3 (high) | 11 | 0.727 | 0.455 | 1 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E3_hit5_relevant | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E3_hit5_relevant | 0 | 61 | 0 | 0 | 0 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E3_hit5_relevant | T1 (low) | 11 | 0.091 | 0 | 0.273 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E3_hit5_relevant | T2 | 12 | 0 | 0 | 0 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E3_hit5_relevant | T3 (high) | 11 | 0.182 | 0 | 0.455 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_claude-sonnet-5.5_a | no record | 68 | 0.176 | 0.088 | 0.265 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_claude-sonnet-5.5_a | 0 | 61 | 0.328 | 0.230 | 0.426 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_claude-sonnet-5.5_a | T1 (low) | 11 | 0.636 | 0.455 | 0.727 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_claude-sonnet-5.5_a | T2 | 12 | 0.417 | 0.250 | 0.583 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_claude-sonnet-5.5_a | T3 (high) | 11 | 0.545 | 0.273 | 0.818 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_claude-sonnet-5.5_b | no record | 68 | 0.162 | 0.074 | 0.250 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_claude-sonnet-5.5_b | 0 | 61 | 0.328 | 0.230 | 0.443 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_claude-sonnet-5.5_b | T1 (low) | 11 | 0.636 | 0.455 | 0.727 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_claude-sonnet-5.5_b | T2 | 12 | 0.750 | 0.583 | 0.917 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_claude-sonnet-5.5_b | T3 (high) | 11 | 0.727 | 0.455 | 1 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_gemini-3.8-flash_a | no record | 68 | 0.706 | 0.618 | 0.794 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_gemini-3.8-flash_a | 0 | 61 | 0.623 | 0.525 | 0.705 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_gemini-3.8-flash_a | T1 (low) | 11 | 0.636 | 0.545 | 0.727 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_gemini-3.8-flash_a | T2 | 12 | 0.833 | 0.667 | 1 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_gemini-3.8-flash_a | T3 (high) | 11 | 0.909 | 0.727 | 1 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_gemini-3.8-flash_b | no record | 68 | 0.691 | 0.588 | 0.779 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_gemini-3.8-flash_b | 0 | 61 | 0.639 | 0.541 | 0.738 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_gemini-3.8-flash_b | T1 (low) | 11 | 0.818 | 0.727 | 1 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_gemini-3.8-flash_b | T2 | 12 | 0.833 | 0.667 | 1 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_gemini-3.8-flash_b | T3 (high) | 11 | 0.818 | 0.636 | 1 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_mistral-large-4-0_a | no record | 68 | 0.132 | 0.059 | 0.206 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_mistral-large-4-0_a | 0 | 61 | 0.148 | 0.066 | 0.230 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_mistral-large-4-0_a | T1 (low) | 11 | 0.455 | 0.182 | 0.636 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_mistral-large-4-0_a | T2 | 12 | 0.250 | 0.167 | 0.417 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_mistral-large-4-0_a | T3 (high) | 11 | 0.273 | 0.091 | 0.545 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_mistral-large-4-0_b | no record | 68 | 0.132 | 0.059 | 0.206 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_mistral-large-4-0_b | 0 | 61 | 0.246 | 0.148 | 0.344 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_mistral-large-4-0_b | T1 (low) | 11 | 0.636 | 0.364 | 0.909 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_mistral-large-4-0_b | T2 | 12 | 0.750 | 0.583 | 0.917 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_mistral-large-4-0_b | T3 (high) | 11 | 0.364 | 0.091 | 0.636 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_gpt-5.4-mini_a | no record | 68 | 0.441 | 0.338 | 0.544 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_gpt-5.4-mini_a | 0 | 61 | 0.443 | 0.361 | 0.525 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_gpt-5.4-mini_a | T1 (low) | 11 | 0.545 | 0.364 | 0.727 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_gpt-5.4-mini_a | T2 | 12 | 0.500 | 0.250 | 0.750 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_gpt-5.4-mini_a | T3 (high) | 11 | 0.545 | 0.273 | 0.818 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E4_gpt-5.4-mini_b | no record | 68 | 0.324 | 0.235 | 0.412 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_tags | E4_gpt-5.4-mini_b | 0 | 61 | 0.475 | 0.393 | 0.557 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:11;Mahraganat:4 |
| n_mb_tags | E4_gpt-5.4-mini_b | T1 (low) | 11 | 0.545 | 0.364 | 0.727 | 1 | 1 | Amapiano:6;Kyiv:3;Asian:2 |
| n_mb_tags | E4_gpt-5.4-mini_b | T2 | 12 | 0.750 | 0.583 | 0.917 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E4_gpt-5.4-mini_b | T3 (high) | 11 | 0.545 | 0.273 | 0.818 | 6 | 33 | Neoperreo:5;Asian:6 |
| n_mb_tags | E5_audio_CLAP_deezer_preview_p10 | no record | 55 | 0.736 | 0.662 | 0.804 |  |  | Amapiano:33;Neoperreo:8;Kyiv:5;Asian:1;Mahraganat:8 |
| n_mb_tags | E5_audio_CLAP_deezer_preview_p10 | 0 | 67 | 0.766 | 0.713 | 0.816 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:18;Asian:7;Mahraganat:4 |
| n_mb_tags | E5_audio_CLAP_deezer_preview_p10 | T1 (low) | 12 | 0.842 | 0.775 | 0.900 | 1 | 1 | Amapiano:6;Kyiv:4;Asian:2 |
| n_mb_tags | E5_audio_CLAP_deezer_preview_p10 | T2 | 11 | 0.673 | 0.573 | 0.755 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:5 |
| n_mb_tags | E5_audio_CLAP_deezer_preview_p10 | T3 (high) | 12 | 0.533 | 0.408 | 0.658 | 6 | 33 | Neoperreo:5;Asian:7 |
| n_mb_tags | E5_audio_CLAP_itunes_preview_p10 | no record | 52 | 0.844 | 0.792 | 0.888 |  |  | Amapiano:33;Neoperreo:4;Kyiv:7;Mahraganat:8 |
| n_mb_tags | E5_audio_CLAP_itunes_preview_p10 | 0 | 66 | 0.856 | 0.815 | 0.892 | 0 | 0 | Amapiano:24;Neoperreo:13;Kyiv:19;Asian:6;Mahraganat:4 |
| n_mb_tags | E5_audio_CLAP_itunes_preview_p10 | T1 (low) | 12 | 0.933 | 0.883 | 0.975 | 1 | 1 | Amapiano:6;Kyiv:4;Asian:2 |
| n_mb_tags | E5_audio_CLAP_itunes_preview_p10 | T2 | 11 | 0.864 | 0.700 | 0.973 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:5 |
| n_mb_tags | E5_audio_CLAP_itunes_preview_p10 | T3 (high) | 12 | 0.592 | 0.450 | 0.750 | 6 | 33 | Neoperreo:5;Asian:7 |
| n_mb_tags | E5_audio_MERT_deezer_preview_p10 | no record | 55 | 0.755 | 0.684 | 0.815 |  |  | Amapiano:33;Neoperreo:8;Kyiv:5;Asian:1;Mahraganat:8 |
| n_mb_tags | E5_audio_MERT_deezer_preview_p10 | 0 | 67 | 0.739 | 0.690 | 0.787 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:18;Asian:7;Mahraganat:4 |
| n_mb_tags | E5_audio_MERT_deezer_preview_p10 | T1 (low) | 12 | 0.758 | 0.583 | 0.917 | 1 | 1 | Amapiano:6;Kyiv:4;Asian:2 |
| n_mb_tags | E5_audio_MERT_deezer_preview_p10 | T2 | 11 | 0.736 | 0.609 | 0.827 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:5 |
| n_mb_tags | E5_audio_MERT_deezer_preview_p10 | T3 (high) | 12 | 0.550 | 0.433 | 0.675 | 6 | 33 | Neoperreo:5;Asian:7 |
| n_mb_tags | E5_audio_MERT_itunes_preview_p10 | no record | 52 | 0.748 | 0.683 | 0.806 |  |  | Amapiano:33;Neoperreo:4;Kyiv:7;Mahraganat:8 |
| n_mb_tags | E5_audio_MERT_itunes_preview_p10 | 0 | 66 | 0.680 | 0.632 | 0.730 | 0 | 0 | Amapiano:24;Neoperreo:13;Kyiv:19;Asian:6;Mahraganat:4 |
| n_mb_tags | E5_audio_MERT_itunes_preview_p10 | T1 (low) | 12 | 0.808 | 0.691 | 0.900 | 1 | 1 | Amapiano:6;Kyiv:4;Asian:2 |
| n_mb_tags | E5_audio_MERT_itunes_preview_p10 | T2 | 11 | 0.609 | 0.500 | 0.718 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:5 |
| n_mb_tags | E5_audio_MERT_itunes_preview_p10 | T3 (high) | 12 | 0.433 | 0.300 | 0.542 | 6 | 33 | Neoperreo:5;Asian:7 |
| n_mb_tags | E5_audio_MERT_pooled_preview_p10 | no record | 59 | 0.734 | 0.668 | 0.792 |  |  | Amapiano:33;Neoperreo:8;Kyiv:7;Asian:1;Mahraganat:10 |
| n_mb_tags | E5_audio_MERT_pooled_preview_p10 | 0 | 68 | 0.721 | 0.671 | 0.769 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:19;Asian:7;Mahraganat:4 |
| n_mb_tags | E5_audio_MERT_pooled_preview_p10 | T1 (low) | 12 | 0.783 | 0.633 | 0.917 | 1 | 1 | Amapiano:6;Kyiv:4;Asian:2 |
| n_mb_tags | E5_audio_MERT_pooled_preview_p10 | T2 | 11 | 0.682 | 0.545 | 0.791 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:5 |
| n_mb_tags | E5_audio_MERT_pooled_preview_p10 | T3 (high) | 12 | 0.492 | 0.367 | 0.600 | 6 | 33 | Neoperreo:5;Asian:7 |
| n_mb_tags | E5_tag_binary_E2_inventory_p10 | no record | 32 | 0.759 | 0.684 | 0.825 |  |  | Amapiano:21;Neoperreo:5;Kyiv:1;Asian:1;Mahraganat:4 |
| n_mb_tags | E5_tag_binary_E2_inventory_p10 | 0 | 55 | 0.655 | 0.600 | 0.707 | 0 | 0 | Amapiano:22;Neoperreo:14;Kyiv:9;Asian:6;Mahraganat:4 |
| n_mb_tags | E5_tag_binary_E2_inventory_p10 | T1 (low) | 12 | 0.583 | 0.408 | 0.725 | 1 | 1 | Amapiano:6;Kyiv:4;Asian:2 |
| n_mb_tags | E5_tag_binary_E2_inventory_p10 | T2 | 12 | 0.633 | 0.542 | 0.733 | 1 | 5 | Amapiano:2;Neoperreo:4;Asian:6 |
| n_mb_tags | E5_tag_binary_E2_inventory_p10 | T3 (high) | 12 | 0.633 | 0.533 | 0.733 | 6 | 33 | Neoperreo:5;Asian:7 |
| n_mb_genres | E2_relevant_label | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E2_relevant_label | 0 | 64 | 0.062 | 0.016 | 0.125 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E2_relevant_label | T1 (low) | 10 | 0.600 | 0.400 | 0.700 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E2_relevant_label | T2 | 11 | 0.545 | 0.455 | 0.727 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E2_relevant_label | T3 (high) | 10 | 0.600 | 0.300 | 0.900 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E3_hit5_any | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E3_hit5_any | 0 | 64 | 0.047 | 0 | 0.094 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E3_hit5_any | T1 (low) | 10 | 0.400 | 0.400 | 0.400 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E3_hit5_any | T2 | 11 | 0.364 | 0.091 | 0.636 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E3_hit5_any | T3 (high) | 10 | 0.800 | 0.500 | 1 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E3_hit5_relevant | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E3_hit5_relevant | 0 | 64 | 0 | 0 | 0 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E3_hit5_relevant | T1 (low) | 10 | 0.100 | 0 | 0.300 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E3_hit5_relevant | T2 | 11 | 0.091 | 0 | 0.273 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E3_hit5_relevant | T3 (high) | 10 | 0.100 | 0 | 0.300 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_claude-sonnet-5.5_a | no record | 68 | 0.176 | 0.103 | 0.265 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_claude-sonnet-5.5_a | 0 | 64 | 0.359 | 0.250 | 0.469 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_claude-sonnet-5.5_a | T1 (low) | 10 | 0.500 | 0.300 | 0.600 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_claude-sonnet-5.5_a | T2 | 11 | 0.455 | 0.182 | 0.727 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_claude-sonnet-5.5_a | T3 (high) | 10 | 0.500 | 0.200 | 0.800 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_claude-sonnet-5.5_b | no record | 68 | 0.162 | 0.074 | 0.250 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_claude-sonnet-5.5_b | 0 | 64 | 0.359 | 0.250 | 0.469 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_claude-sonnet-5.5_b | T1 (low) | 10 | 0.600 | 0.400 | 0.700 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_claude-sonnet-5.5_b | T2 | 11 | 0.727 | 0.545 | 0.909 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_claude-sonnet-5.5_b | T3 (high) | 10 | 0.700 | 0.400 | 0.900 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_gemini-3.8-flash_a | no record | 68 | 0.706 | 0.603 | 0.794 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_gemini-3.8-flash_a | 0 | 64 | 0.625 | 0.531 | 0.719 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_gemini-3.8-flash_a | T1 (low) | 10 | 0.700 | 0.700 | 0.700 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_gemini-3.8-flash_a | T2 | 11 | 0.818 | 0.636 | 1 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_gemini-3.8-flash_a | T3 (high) | 10 | 0.900 | 0.700 | 1 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_gemini-3.8-flash_b | no record | 68 | 0.691 | 0.603 | 0.779 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_gemini-3.8-flash_b | 0 | 64 | 0.656 | 0.562 | 0.750 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_gemini-3.8-flash_b | T1 (low) | 10 | 0.800 | 0.700 | 1 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_gemini-3.8-flash_b | T2 | 11 | 0.818 | 0.636 | 1 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_gemini-3.8-flash_b | T3 (high) | 10 | 0.800 | 0.600 | 1 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_mistral-large-4-0_a | no record | 68 | 0.132 | 0.059 | 0.206 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_mistral-large-4-0_a | 0 | 64 | 0.156 | 0.078 | 0.234 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_mistral-large-4-0_a | T1 (low) | 10 | 0.400 | 0.200 | 0.600 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_mistral-large-4-0_a | T2 | 11 | 0.273 | 0.091 | 0.545 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_mistral-large-4-0_a | T3 (high) | 10 | 0.300 | 0.100 | 0.600 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_mistral-large-4-0_b | no record | 68 | 0.132 | 0.059 | 0.206 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_mistral-large-4-0_b | 0 | 64 | 0.266 | 0.172 | 0.359 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_mistral-large-4-0_b | T1 (low) | 10 | 0.700 | 0.500 | 0.900 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_mistral-large-4-0_b | T2 | 11 | 0.545 | 0.455 | 0.727 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_mistral-large-4-0_b | T3 (high) | 10 | 0.500 | 0.200 | 0.800 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_gpt-5.4-mini_a | no record | 68 | 0.441 | 0.338 | 0.544 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_gpt-5.4-mini_a | 0 | 64 | 0.453 | 0.359 | 0.547 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_gpt-5.4-mini_a | T1 (low) | 10 | 0.500 | 0.300 | 0.600 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_gpt-5.4-mini_a | T2 | 11 | 0.545 | 0.273 | 0.818 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_gpt-5.4-mini_a | T3 (high) | 10 | 0.500 | 0.200 | 0.800 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E4_gpt-5.4-mini_b | no record | 68 | 0.324 | 0.235 | 0.412 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_genres | E4_gpt-5.4-mini_b | 0 | 64 | 0.484 | 0.406 | 0.562 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:8;Asian:14;Mahraganat:4 |
| n_mb_genres | E4_gpt-5.4-mini_b | T1 (low) | 10 | 0.600 | 0.400 | 0.700 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:3 |
| n_mb_genres | E4_gpt-5.4-mini_b | T2 | 11 | 0.636 | 0.455 | 0.818 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E4_gpt-5.4-mini_b | T3 (high) | 10 | 0.600 | 0.300 | 0.900 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E5_audio_CLAP_deezer_preview_p10 | no record | 55 | 0.736 | 0.660 | 0.802 |  |  | Amapiano:33;Neoperreo:8;Kyiv:5;Asian:1;Mahraganat:8 |
| n_mb_genres | E5_audio_CLAP_deezer_preview_p10 | 0 | 70 | 0.746 | 0.696 | 0.794 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:18;Asian:10;Mahraganat:4 |
| n_mb_genres | E5_audio_CLAP_deezer_preview_p10 | T1 (low) | 11 | 0.927 | 0.855 | 0.982 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:4 |
| n_mb_genres | E5_audio_CLAP_deezer_preview_p10 | T2 | 10 | 0.650 | 0.560 | 0.730 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E5_audio_CLAP_deezer_preview_p10 | T3 (high) | 11 | 0.573 | 0.436 | 0.700 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E5_audio_CLAP_itunes_preview_p10 | no record | 52 | 0.844 | 0.794 | 0.887 |  |  | Amapiano:33;Neoperreo:4;Kyiv:7;Mahraganat:8 |
| n_mb_genres | E5_audio_CLAP_itunes_preview_p10 | 0 | 69 | 0.841 | 0.797 | 0.880 | 0 | 0 | Amapiano:24;Neoperreo:13;Kyiv:19;Asian:9;Mahraganat:4 |
| n_mb_genres | E5_audio_CLAP_itunes_preview_p10 | T1 (low) | 11 | 0.982 | 0.955 | 1 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:4 |
| n_mb_genres | E5_audio_CLAP_itunes_preview_p10 | T2 | 10 | 0.780 | 0.630 | 0.920 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E5_audio_CLAP_itunes_preview_p10 | T3 (high) | 11 | 0.700 | 0.518 | 0.873 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E5_audio_MERT_deezer_preview_p10 | no record | 55 | 0.755 | 0.685 | 0.815 |  |  | Amapiano:33;Neoperreo:8;Kyiv:5;Asian:1;Mahraganat:8 |
| n_mb_genres | E5_audio_MERT_deezer_preview_p10 | 0 | 70 | 0.721 | 0.670 | 0.771 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:18;Asian:10;Mahraganat:4 |
| n_mb_genres | E5_audio_MERT_deezer_preview_p10 | T1 (low) | 11 | 0.827 | 0.636 | 1 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:4 |
| n_mb_genres | E5_audio_MERT_deezer_preview_p10 | T2 | 10 | 0.730 | 0.660 | 0.800 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E5_audio_MERT_deezer_preview_p10 | T3 (high) | 11 | 0.582 | 0.445 | 0.709 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E5_audio_MERT_itunes_preview_p10 | no record | 52 | 0.748 | 0.683 | 0.804 |  |  | Amapiano:33;Neoperreo:4;Kyiv:7;Mahraganat:8 |
| n_mb_genres | E5_audio_MERT_itunes_preview_p10 | 0 | 69 | 0.664 | 0.614 | 0.712 | 0 | 0 | Amapiano:24;Neoperreo:13;Kyiv:19;Asian:9;Mahraganat:4 |
| n_mb_genres | E5_audio_MERT_itunes_preview_p10 | T1 (low) | 11 | 0.882 | 0.755 | 0.982 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:4 |
| n_mb_genres | E5_audio_MERT_itunes_preview_p10 | T2 | 10 | 0.580 | 0.490 | 0.670 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E5_audio_MERT_itunes_preview_p10 | T3 (high) | 11 | 0.473 | 0.336 | 0.600 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E5_audio_MERT_pooled_preview_p10 | no record | 59 | 0.734 | 0.669 | 0.790 |  |  | Amapiano:33;Neoperreo:8;Kyiv:7;Asian:1;Mahraganat:10 |
| n_mb_genres | E5_audio_MERT_pooled_preview_p10 | 0 | 71 | 0.704 | 0.654 | 0.754 | 0 | 0 | Amapiano:24;Neoperreo:14;Kyiv:19;Asian:10;Mahraganat:4 |
| n_mb_genres | E5_audio_MERT_pooled_preview_p10 | T1 (low) | 11 | 0.855 | 0.682 | 0.991 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:4 |
| n_mb_genres | E5_audio_MERT_pooled_preview_p10 | T2 | 10 | 0.660 | 0.570 | 0.740 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:5 |
| n_mb_genres | E5_audio_MERT_pooled_preview_p10 | T3 (high) | 11 | 0.527 | 0.400 | 0.655 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E5_tag_binary_E2_inventory_p10 | no record | 32 | 0.759 | 0.684 | 0.822 |  |  | Amapiano:21;Neoperreo:5;Kyiv:1;Asian:1;Mahraganat:4 |
| n_mb_genres | E5_tag_binary_E2_inventory_p10 | 0 | 58 | 0.636 | 0.583 | 0.688 | 0 | 0 | Amapiano:22;Neoperreo:14;Kyiv:9;Asian:9;Mahraganat:4 |
| n_mb_genres | E5_tag_binary_E2_inventory_p10 | T1 (low) | 11 | 0.700 | 0.509 | 0.855 | 1 | 1 | Amapiano:6;Neoperreo:1;Kyiv:4 |
| n_mb_genres | E5_tag_binary_E2_inventory_p10 | T2 | 11 | 0.664 | 0.536 | 0.791 | 1 | 4 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_genres | E5_tag_binary_E2_inventory_p10 | T3 (high) | 11 | 0.573 | 0.509 | 0.636 | 4 | 25 | Amapiano:1;Neoperreo:4;Asian:6 |
| n_mb_relations | E2_relevant_label | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E2_relevant_label | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E2_relevant_label | T1 (low) | 28 | 0.036 | 0 | 0.107 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E2_relevant_label | T2 | 30 | 0.167 | 0.067 | 0.300 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E2_relevant_label | T3 (high) | 35 | 0.457 | 0.314 | 0.600 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E3_hit5_any | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E3_hit5_any | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E3_hit5_any | T1 (low) | 28 | 0.036 | 0 | 0.107 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E3_hit5_any | T2 | 30 | 0.200 | 0.067 | 0.333 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E3_hit5_any | T3 (high) | 35 | 0.343 | 0.200 | 0.486 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E3_hit5_relevant | no record | 68 | 0 | 0 | 0 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E3_hit5_relevant | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E3_hit5_relevant | T1 (low) | 28 | 0 | 0 | 0 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E3_hit5_relevant | T2 | 30 | 0.033 | 0 | 0.100 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E3_hit5_relevant | T3 (high) | 35 | 0.057 | 0 | 0.143 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_claude-sonnet-5.5_a | no record | 68 | 0.176 | 0.088 | 0.265 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_claude-sonnet-5.5_a | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_claude-sonnet-5.5_a | T1 (low) | 28 | 0.321 | 0.179 | 0.464 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_claude-sonnet-5.5_a | T2 | 30 | 0.367 | 0.233 | 0.467 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_claude-sonnet-5.5_a | T3 (high) | 35 | 0.514 | 0.371 | 0.657 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_claude-sonnet-5.5_b | no record | 68 | 0.162 | 0.088 | 0.250 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_claude-sonnet-5.5_b | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_claude-sonnet-5.5_b | T1 (low) | 28 | 0.357 | 0.179 | 0.536 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_claude-sonnet-5.5_b | T2 | 30 | 0.433 | 0.300 | 0.567 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_claude-sonnet-5.5_b | T3 (high) | 35 | 0.600 | 0.457 | 0.743 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_gemini-3.8-flash_a | no record | 68 | 0.706 | 0.603 | 0.794 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_gemini-3.8-flash_a | 0 | 2 | 1 | 1 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_gemini-3.8-flash_a | T1 (low) | 28 | 0.571 | 0.429 | 0.714 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_gemini-3.8-flash_a | T2 | 30 | 0.633 | 0.533 | 0.733 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_gemini-3.8-flash_a | T3 (high) | 35 | 0.800 | 0.686 | 0.886 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_gemini-3.8-flash_b | no record | 68 | 0.691 | 0.588 | 0.779 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_gemini-3.8-flash_b | 0 | 2 | 1 | 1 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_gemini-3.8-flash_b | T1 (low) | 28 | 0.607 | 0.464 | 0.750 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_gemini-3.8-flash_b | T2 | 30 | 0.667 | 0.533 | 0.800 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_gemini-3.8-flash_b | T3 (high) | 35 | 0.800 | 0.686 | 0.914 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_mistral-large-4-0_a | no record | 68 | 0.132 | 0.059 | 0.206 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_mistral-large-4-0_a | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_mistral-large-4-0_a | T1 (low) | 28 | 0.143 | 0.036 | 0.286 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_mistral-large-4-0_a | T2 | 30 | 0.167 | 0.067 | 0.300 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_mistral-large-4-0_a | T3 (high) | 35 | 0.314 | 0.200 | 0.457 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_mistral-large-4-0_b | no record | 68 | 0.132 | 0.059 | 0.206 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_mistral-large-4-0_b | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_mistral-large-4-0_b | T1 (low) | 28 | 0.286 | 0.143 | 0.464 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_mistral-large-4-0_b | T2 | 30 | 0.433 | 0.267 | 0.600 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_mistral-large-4-0_b | T3 (high) | 35 | 0.400 | 0.257 | 0.543 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_gpt-5.4-mini_a | no record | 68 | 0.441 | 0.338 | 0.544 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_gpt-5.4-mini_a | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_gpt-5.4-mini_a | T1 (low) | 28 | 0.429 | 0.286 | 0.571 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_gpt-5.4-mini_a | T2 | 30 | 0.533 | 0.467 | 0.600 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_gpt-5.4-mini_a | T3 (high) | 35 | 0.486 | 0.343 | 0.629 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E4_gpt-5.4-mini_b | no record | 68 | 0.324 | 0.235 | 0.412 |  |  | Amapiano:36;Neoperreo:13;Kyiv:4;Asian:1;Mahraganat:14 |
| n_mb_relations | E4_gpt-5.4-mini_b | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E4_gpt-5.4-mini_b | T1 (low) | 28 | 0.536 | 0.393 | 0.679 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:1;Asian:8;Mahraganat:1 |
| n_mb_relations | E4_gpt-5.4-mini_b | T2 | 30 | 0.533 | 0.467 | 0.633 | 4 | 9 | Amapiano:11;Neoperreo:5;Kyiv:9;Asian:3;Mahraganat:2 |
| n_mb_relations | E4_gpt-5.4-mini_b | T3 (high) | 35 | 0.543 | 0.400 | 0.686 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:1;Asian:14;Mahraganat:1 |
| n_mb_relations | E5_audio_CLAP_deezer_preview_p10 | no record | 55 | 0.736 | 0.662 | 0.804 |  |  | Amapiano:33;Neoperreo:8;Kyiv:5;Asian:1;Mahraganat:8 |
| n_mb_relations | E5_audio_CLAP_deezer_preview_p10 | 0 | 2 | 0.800 | 0.600 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E5_audio_CLAP_deezer_preview_p10 | T1 (low) | 28 | 0.779 | 0.700 | 0.846 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:4;Asian:5;Mahraganat:1 |
| n_mb_relations | E5_audio_CLAP_deezer_preview_p10 | T2 | 36 | 0.803 | 0.731 | 0.872 | 5 | 9 | Amapiano:11;Neoperreo:5;Kyiv:16;Asian:2;Mahraganat:2 |
| n_mb_relations | E5_audio_CLAP_deezer_preview_p10 | T3 (high) | 36 | 0.636 | 0.567 | 0.703 | 10 | 87 | Amapiano:7;Neoperreo:12;Kyiv:2;Asian:14;Mahraganat:1 |
| n_mb_relations | E5_audio_CLAP_itunes_preview_p10 | no record | 52 | 0.844 | 0.790 | 0.890 |  |  | Amapiano:33;Neoperreo:4;Kyiv:7;Mahraganat:8 |
| n_mb_relations | E5_audio_CLAP_itunes_preview_p10 | 0 | 2 | 1 | 1 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E5_audio_CLAP_itunes_preview_p10 | T1 (low) | 28 | 0.879 | 0.825 | 0.932 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:5;Asian:4;Mahraganat:1 |
| n_mb_relations | E5_audio_CLAP_itunes_preview_p10 | T2 | 35 | 0.891 | 0.846 | 0.934 | 5 | 9 | Amapiano:11;Neoperreo:4;Kyiv:16;Asian:2;Mahraganat:2 |
| n_mb_relations | E5_audio_CLAP_itunes_preview_p10 | T3 (high) | 36 | 0.736 | 0.656 | 0.819 | 10 | 87 | Amapiano:7;Neoperreo:12;Kyiv:2;Asian:14;Mahraganat:1 |
| n_mb_relations | E5_audio_MERT_deezer_preview_p10 | no record | 55 | 0.755 | 0.684 | 0.815 |  |  | Amapiano:33;Neoperreo:8;Kyiv:5;Asian:1;Mahraganat:8 |
| n_mb_relations | E5_audio_MERT_deezer_preview_p10 | 0 | 2 | 0.950 | 0.900 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E5_audio_MERT_deezer_preview_p10 | T1 (low) | 28 | 0.757 | 0.693 | 0.818 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:4;Asian:5;Mahraganat:1 |
| n_mb_relations | E5_audio_MERT_deezer_preview_p10 | T2 | 36 | 0.781 | 0.700 | 0.853 | 5 | 9 | Amapiano:11;Neoperreo:5;Kyiv:16;Asian:2;Mahraganat:2 |
| n_mb_relations | E5_audio_MERT_deezer_preview_p10 | T3 (high) | 36 | 0.614 | 0.522 | 0.706 | 10 | 87 | Amapiano:7;Neoperreo:12;Kyiv:2;Asian:14;Mahraganat:1 |
| n_mb_relations | E5_audio_MERT_itunes_preview_p10 | no record | 52 | 0.748 | 0.685 | 0.800 |  |  | Amapiano:33;Neoperreo:4;Kyiv:7;Mahraganat:8 |
| n_mb_relations | E5_audio_MERT_itunes_preview_p10 | 0 | 2 | 0.850 | 0.700 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E5_audio_MERT_itunes_preview_p10 | T1 (low) | 28 | 0.718 | 0.653 | 0.782 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:5;Asian:4;Mahraganat:1 |
| n_mb_relations | E5_audio_MERT_itunes_preview_p10 | T2 | 35 | 0.714 | 0.637 | 0.789 | 5 | 9 | Amapiano:11;Neoperreo:4;Kyiv:16;Asian:2;Mahraganat:2 |
| n_mb_relations | E5_audio_MERT_itunes_preview_p10 | T3 (high) | 36 | 0.547 | 0.469 | 0.617 | 10 | 87 | Amapiano:7;Neoperreo:12;Kyiv:2;Asian:14;Mahraganat:1 |
| n_mb_relations | E5_audio_MERT_pooled_preview_p10 | no record | 59 | 0.734 | 0.668 | 0.793 |  |  | Amapiano:33;Neoperreo:8;Kyiv:7;Asian:1;Mahraganat:10 |
| n_mb_relations | E5_audio_MERT_pooled_preview_p10 | 0 | 2 | 0.900 | 0.800 | 1 | 0 | 0 | Amapiano:2 |
| n_mb_relations | E5_audio_MERT_pooled_preview_p10 | T1 (low) | 29 | 0.728 | 0.662 | 0.797 | 1 | 4 | Amapiano:12;Neoperreo:6;Kyiv:5;Asian:5;Mahraganat:1 |
| n_mb_relations | E5_audio_MERT_pooled_preview_p10 | T2 | 36 | 0.764 | 0.692 | 0.836 | 5 | 9 | Amapiano:11;Neoperreo:5;Kyiv:16;Asian:2;Mahraganat:2 |
| n_mb_relations | E5_audio_MERT_pooled_preview_p10 | T3 (high) | 36 | 0.594 | 0.503 | 0.675 | 10 | 87 | Amapiano:7;Neoperreo:12;Kyiv:2;Asian:14;Mahraganat:1 |
| n_mb_relations | E5_tag_binary_E2_inventory_p10 | no record | 32 | 0.759 | 0.681 | 0.822 |  |  | Amapiano:21;Neoperreo:5;Kyiv:1;Asian:1;Mahraganat:4 |
| n_mb_relations | E5_tag_binary_E2_inventory_p10 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | Amapiano:1 |
| n_mb_relations | E5_tag_binary_E2_inventory_p10 | T1 (low) | 23 | 0.757 | 0.678 | 0.817 | 1 | 4 | Amapiano:11;Neoperreo:6;Kyiv:1;Asian:4;Mahraganat:1 |
| n_mb_relations | E5_tag_binary_E2_inventory_p10 | T2 | 30 | 0.680 | 0.630 | 0.727 | 5 | 9 | Amapiano:11;Neoperreo:5;Kyiv:10;Asian:2;Mahraganat:2 |
| n_mb_relations | E5_tag_binary_E2_inventory_p10 | T3 (high) | 37 | 0.524 | 0.438 | 0.608 | 9 | 87 | Amapiano:7;Neoperreo:12;Kyiv:2;Asian:15;Mahraganat:1 |
| n_wd_statements | E2_relevant_label | no record | 130 | 0.038 | 0.008 | 0.077 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E2_relevant_label | T1 (low) | 11 | 0.364 | 0.182 | 0.545 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E2_relevant_label | T2 | 11 | 0.818 | 0.727 | 1 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E2_relevant_label | T3 (high) | 11 | 0.364 | 0.182 | 0.545 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E3_hit5_any | no record | 130 | 0.046 | 0.015 | 0.085 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E3_hit5_any | T1 (low) | 11 | 0.273 | 0.091 | 0.457 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E3_hit5_any | T2 | 11 | 0.455 | 0.182 | 0.727 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E3_hit5_any | T3 (high) | 11 | 0.455 | 0.182 | 0.727 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E3_hit5_relevant | no record | 130 | 0.008 | 0 | 0.023 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E3_hit5_relevant | T1 (low) | 11 | 0 | 0 | 0 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E3_hit5_relevant | T2 | 11 | 0 | 0 | 0 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E3_hit5_relevant | T3 (high) | 11 | 0.182 | 0 | 0.364 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_claude-sonnet-5.5_a | no record | 130 | 0.223 | 0.162 | 0.292 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_claude-sonnet-5.5_a | T1 (low) | 11 | 0.636 | 0.364 | 0.909 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_claude-sonnet-5.5_a | T2 | 11 | 0.727 | 0.455 | 0.909 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_claude-sonnet-5.5_a | T3 (high) | 11 | 0.545 | 0.273 | 0.818 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_claude-sonnet-5.5_b | no record | 130 | 0.246 | 0.177 | 0.315 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_claude-sonnet-5.5_b | T1 (low) | 11 | 0.545 | 0.273 | 0.818 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_claude-sonnet-5.5_b | T2 | 11 | 0.909 | 0.727 | 1 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_claude-sonnet-5.5_b | T3 (high) | 11 | 0.636 | 0.364 | 0.909 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_gemini-3.8-flash_a | no record | 130 | 0.662 | 0.592 | 0.731 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_gemini-3.8-flash_a | T1 (low) | 11 | 0.727 | 0.545 | 0.909 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_gemini-3.8-flash_a | T2 | 11 | 1 | 1 | 1 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_gemini-3.8-flash_a | T3 (high) | 11 | 0.727 | 0.455 | 0.909 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_gemini-3.8-flash_b | no record | 130 | 0.669 | 0.600 | 0.738 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_gemini-3.8-flash_b | T1 (low) | 11 | 0.727 | 0.455 | 0.909 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_gemini-3.8-flash_b | T2 | 11 | 1 | 1 | 1 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_gemini-3.8-flash_b | T3 (high) | 11 | 0.727 | 0.455 | 1 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_mistral-large-4-0_a | no record | 130 | 0.138 | 0.085 | 0.200 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_mistral-large-4-0_a | T1 (low) | 11 | 0.182 | 0 | 0.455 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_mistral-large-4-0_a | T2 | 11 | 0.545 | 0.364 | 0.727 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_mistral-large-4-0_a | T3 (high) | 11 | 0.273 | 0.091 | 0.455 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_mistral-large-4-0_b | no record | 130 | 0.208 | 0.146 | 0.277 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_mistral-large-4-0_b | T1 (low) | 11 | 0.182 | 0 | 0.364 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_mistral-large-4-0_b | T2 | 11 | 0.909 | 0.727 | 1 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_mistral-large-4-0_b | T3 (high) | 11 | 0.455 | 0.273 | 0.727 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_gpt-5.4-mini_a | no record | 130 | 0.423 | 0.354 | 0.492 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_gpt-5.4-mini_a | T1 (low) | 11 | 0.545 | 0.273 | 0.818 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_gpt-5.4-mini_a | T2 | 11 | 0.727 | 0.455 | 0.909 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_gpt-5.4-mini_a | T3 (high) | 11 | 0.545 | 0.273 | 0.818 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E4_gpt-5.4-mini_b | no record | 130 | 0.385 | 0.315 | 0.454 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wd_statements | E4_gpt-5.4-mini_b | T1 (low) | 11 | 0.455 | 0.182 | 0.727 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E4_gpt-5.4-mini_b | T2 | 11 | 0.909 | 0.727 | 1 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E4_gpt-5.4-mini_b | T3 (high) | 11 | 0.636 | 0.364 | 0.909 | 49 | 283 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wd_statements | E5_audio_CLAP_deezer_preview_p10 | no record | 125 | 0.770 | 0.728 | 0.810 |  |  | Amapiano:57;Neoperreo:23;Kyiv:27;Asian:7;Mahraganat:11 |
| n_wd_statements | E5_audio_CLAP_deezer_preview_p10 | T1 (low) | 10 | 0.650 | 0.560 | 0.740 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:4 |
| n_wd_statements | E5_audio_CLAP_deezer_preview_p10 | T2 | 10 | 0.880 | 0.860 | 0.900 | 24 | 45 | Amapiano:4;Neoperreo:4;Asian:2 |
| n_wd_statements | E5_audio_CLAP_deezer_preview_p10 | T3 (high) | 12 | 0.342 | 0.217 | 0.467 | 49 | 283 | Neoperreo:2;Asian:9;Mahraganat:1 |
| n_wd_statements | E5_audio_CLAP_itunes_preview_p10 | no record | 121 | 0.865 | 0.835 | 0.893 |  |  | Amapiano:57;Neoperreo:18;Kyiv:30;Asian:5;Mahraganat:11 |
| n_wd_statements | E5_audio_CLAP_itunes_preview_p10 | T1 (low) | 10 | 0.740 | 0.600 | 0.860 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:4 |
| n_wd_statements | E5_audio_CLAP_itunes_preview_p10 | T2 | 10 | 0.970 | 0.950 | 0.990 | 24 | 45 | Amapiano:4;Neoperreo:4;Asian:2 |
| n_wd_statements | E5_audio_CLAP_itunes_preview_p10 | T3 (high) | 12 | 0.533 | 0.367 | 0.717 | 49 | 283 | Neoperreo:2;Asian:9;Mahraganat:1 |
| n_wd_statements | E5_audio_MERT_deezer_preview_p10 | no record | 125 | 0.766 | 0.725 | 0.807 |  |  | Amapiano:57;Neoperreo:23;Kyiv:27;Asian:7;Mahraganat:11 |
| n_wd_statements | E5_audio_MERT_deezer_preview_p10 | T1 (low) | 10 | 0.590 | 0.420 | 0.750 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:4 |
| n_wd_statements | E5_audio_MERT_deezer_preview_p10 | T2 | 10 | 0.800 | 0.600 | 0.910 | 24 | 45 | Amapiano:4;Neoperreo:4;Asian:2 |
| n_wd_statements | E5_audio_MERT_deezer_preview_p10 | T3 (high) | 12 | 0.425 | 0.283 | 0.567 | 49 | 283 | Neoperreo:2;Asian:9;Mahraganat:1 |
| n_wd_statements | E5_audio_MERT_itunes_preview_p10 | no record | 121 | 0.732 | 0.693 | 0.770 |  |  | Amapiano:57;Neoperreo:18;Kyiv:30;Asian:5;Mahraganat:11 |
| n_wd_statements | E5_audio_MERT_itunes_preview_p10 | T1 (low) | 10 | 0.600 | 0.490 | 0.710 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:4 |
| n_wd_statements | E5_audio_MERT_itunes_preview_p10 | T2 | 10 | 0.740 | 0.600 | 0.830 | 24 | 45 | Amapiano:4;Neoperreo:4;Asian:2 |
| n_wd_statements | E5_audio_MERT_itunes_preview_p10 | T3 (high) | 12 | 0.283 | 0.183 | 0.383 | 49 | 283 | Neoperreo:2;Asian:9;Mahraganat:1 |
| n_wd_statements | E5_audio_MERT_pooled_preview_p10 | no record | 130 | 0.745 | 0.702 | 0.784 |  |  | Amapiano:57;Neoperreo:23;Kyiv:30;Asian:7;Mahraganat:13 |
| n_wd_statements | E5_audio_MERT_pooled_preview_p10 | T1 (low) | 10 | 0.590 | 0.450 | 0.710 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:4 |
| n_wd_statements | E5_audio_MERT_pooled_preview_p10 | T2 | 10 | 0.790 | 0.610 | 0.900 | 24 | 45 | Amapiano:4;Neoperreo:4;Asian:2 |
| n_wd_statements | E5_audio_MERT_pooled_preview_p10 | T3 (high) | 12 | 0.367 | 0.225 | 0.500 | 49 | 283 | Neoperreo:2;Asian:9;Mahraganat:1 |
| n_wd_statements | E5_tag_binary_E2_inventory_p10 | no record | 89 | 0.726 | 0.685 | 0.763 |  |  | Amapiano:43;Neoperreo:20;Kyiv:14;Asian:5;Mahraganat:7 |
| n_wd_statements | E5_tag_binary_E2_inventory_p10 | T1 (low) | 11 | 0.436 | 0.236 | 0.600 | 10 | 21 | Amapiano:4;Neoperreo:2;Asian:5 |
| n_wd_statements | E5_tag_binary_E2_inventory_p10 | T2 | 11 | 0.655 | 0.536 | 0.773 | 23 | 45 | Amapiano:4;Neoperreo:4;Asian:3 |
| n_wd_statements | E5_tag_binary_E2_inventory_p10 | T3 (high) | 12 | 0.492 | 0.383 | 0.608 | 49 | 283 | Neoperreo:2;Asian:9;Mahraganat:1 |
| n_wiki_langs | E2_relevant_label | no record | 130 | 0.038 | 0.008 | 0.077 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E2_relevant_label | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E2_relevant_label | T1 (low) | 11 | 0.455 | 0.273 | 0.636 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E2_relevant_label | T2 | 11 | 0.818 | 0.636 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E2_relevant_label | T3 (high) | 10 | 0.300 | 0.200 | 0.500 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E3_hit5_any | no record | 130 | 0.046 | 0.015 | 0.077 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E3_hit5_any | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E3_hit5_any | T1 (low) | 11 | 0.273 | 0.091 | 0.455 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E3_hit5_any | T2 | 11 | 0.545 | 0.364 | 0.730 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E3_hit5_any | T3 (high) | 10 | 0.400 | 0.100 | 0.700 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E3_hit5_relevant | no record | 130 | 0.008 | 0 | 0.023 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E3_hit5_relevant | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E3_hit5_relevant | T1 (low) | 11 | 0 | 0 | 0 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E3_hit5_relevant | T2 | 11 | 0 | 0 | 0 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E3_hit5_relevant | T3 (high) | 10 | 0.200 | 0 | 0.400 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_claude-sonnet-5.5_a | no record | 130 | 0.223 | 0.162 | 0.292 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_claude-sonnet-5.5_a | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_claude-sonnet-5.5_a | T1 (low) | 11 | 0.727 | 0.545 | 0.909 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_claude-sonnet-5.5_a | T2 | 11 | 0.727 | 0.455 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_claude-sonnet-5.5_a | T3 (high) | 10 | 0.500 | 0.200 | 0.800 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_claude-sonnet-5.5_b | no record | 130 | 0.246 | 0.177 | 0.315 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_claude-sonnet-5.5_b | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_claude-sonnet-5.5_b | T1 (low) | 11 | 0.727 | 0.455 | 0.909 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_claude-sonnet-5.5_b | T2 | 11 | 0.818 | 0.545 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_claude-sonnet-5.5_b | T3 (high) | 10 | 0.600 | 0.400 | 0.900 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_gemini-3.8-flash_a | no record | 130 | 0.662 | 0.592 | 0.731 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_gemini-3.8-flash_a | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_gemini-3.8-flash_a | T1 (low) | 11 | 0.818 | 0.636 | 1 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gemini-3.8-flash_a | T2 | 11 | 1 | 1 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gemini-3.8-flash_a | T3 (high) | 10 | 0.700 | 0.400 | 0.900 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_gemini-3.8-flash_b | no record | 130 | 0.669 | 0.600 | 0.731 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_gemini-3.8-flash_b | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_gemini-3.8-flash_b | T1 (low) | 11 | 0.818 | 0.545 | 1 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gemini-3.8-flash_b | T2 | 11 | 1 | 1 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gemini-3.8-flash_b | T3 (high) | 10 | 0.700 | 0.400 | 0.900 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_mistral-large-4-0_a | no record | 130 | 0.138 | 0.085 | 0.192 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_mistral-large-4-0_a | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_mistral-large-4-0_a | T1 (low) | 11 | 0.273 | 0.091 | 0.545 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_mistral-large-4-0_a | T2 | 11 | 0.545 | 0.273 | 0.818 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_mistral-large-4-0_a | T3 (high) | 10 | 0.200 | 0.100 | 0.300 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_mistral-large-4-0_b | no record | 130 | 0.208 | 0.146 | 0.277 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_mistral-large-4-0_b | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_mistral-large-4-0_b | T1 (low) | 11 | 0.364 | 0.091 | 0.545 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_mistral-large-4-0_b | T2 | 11 | 0.818 | 0.727 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_mistral-large-4-0_b | T3 (high) | 10 | 0.400 | 0.300 | 0.600 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_gpt-5.4-mini_a | no record | 130 | 0.423 | 0.354 | 0.492 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_gpt-5.4-mini_a | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_gpt-5.4-mini_a | T1 (low) | 11 | 0.545 | 0.273 | 0.818 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gpt-5.4-mini_a | T2 | 11 | 0.818 | 0.636 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gpt-5.4-mini_a | T3 (high) | 10 | 0.500 | 0.200 | 0.800 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E4_gpt-5.4-mini_b | no record | 130 | 0.385 | 0.315 | 0.454 |  |  | Amapiano:60;Neoperreo:28;Kyiv:15;Asian:10;Mahraganat:17 |
| n_wiki_langs | E4_gpt-5.4-mini_b | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E4_gpt-5.4-mini_b | T1 (low) | 11 | 0.636 | 0.455 | 0.818 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gpt-5.4-mini_b | T2 | 11 | 0.818 | 0.727 | 1 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E4_gpt-5.4-mini_b | T3 (high) | 10 | 0.600 | 0.400 | 0.900 | 9 | 62 | Neoperreo:2;Asian:7;Mahraganat:1 |
| n_wiki_langs | E5_audio_CLAP_deezer_preview_p10 | no record | 125 | 0.770 | 0.726 | 0.814 |  |  | Amapiano:57;Neoperreo:23;Kyiv:27;Asian:7;Mahraganat:11 |
| n_wiki_langs | E5_audio_CLAP_deezer_preview_p10 | 0 | 1 | 0.500 | 0.500 | 0.500 | 0 | 0 | Asian:1 |
| n_wiki_langs | E5_audio_CLAP_deezer_preview_p10 | T1 (low) | 10 | 0.710 | 0.580 | 0.820 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_CLAP_deezer_preview_p10 | T2 | 10 | 0.770 | 0.680 | 0.840 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_CLAP_deezer_preview_p10 | T3 (high) | 11 | 0.373 | 0.245 | 0.500 | 9 | 62 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wiki_langs | E5_audio_CLAP_itunes_preview_p10 | no record | 121 | 0.865 | 0.835 | 0.893 |  |  | Amapiano:57;Neoperreo:18;Kyiv:30;Asian:5;Mahraganat:11 |
| n_wiki_langs | E5_audio_CLAP_itunes_preview_p10 | 0 | 1 | 0.100 | 0.100 | 0.100 | 0 | 0 | Asian:1 |
| n_wiki_langs | E5_audio_CLAP_itunes_preview_p10 | T1 (low) | 10 | 0.830 | 0.710 | 0.920 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_CLAP_itunes_preview_p10 | T2 | 10 | 0.910 | 0.810 | 0.990 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_CLAP_itunes_preview_p10 | T3 (high) | 11 | 0.545 | 0.364 | 0.755 | 9 | 62 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wiki_langs | E5_audio_MERT_deezer_preview_p10 | no record | 125 | 0.766 | 0.726 | 0.808 |  |  | Amapiano:57;Neoperreo:23;Kyiv:27;Asian:7;Mahraganat:11 |
| n_wiki_langs | E5_audio_MERT_deezer_preview_p10 | 0 | 1 | 0.500 | 0.500 | 0.500 | 0 | 0 | Asian:1 |
| n_wiki_langs | E5_audio_MERT_deezer_preview_p10 | T1 (low) | 10 | 0.560 | 0.330 | 0.760 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_MERT_deezer_preview_p10 | T2 | 10 | 0.820 | 0.770 | 0.860 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_MERT_deezer_preview_p10 | T3 (high) | 11 | 0.427 | 0.273 | 0.582 | 9 | 62 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wiki_langs | E5_audio_MERT_itunes_preview_p10 | no record | 121 | 0.732 | 0.689 | 0.770 |  |  | Amapiano:57;Neoperreo:18;Kyiv:30;Asian:5;Mahraganat:11 |
| n_wiki_langs | E5_audio_MERT_itunes_preview_p10 | 0 | 1 | 0.100 | 0.100 | 0.100 | 0 | 0 | Asian:1 |
| n_wiki_langs | E5_audio_MERT_itunes_preview_p10 | T1 (low) | 10 | 0.610 | 0.470 | 0.740 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_MERT_itunes_preview_p10 | T2 | 10 | 0.750 | 0.720 | 0.780 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_MERT_itunes_preview_p10 | T3 (high) | 11 | 0.282 | 0.164 | 0.391 | 9 | 62 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wiki_langs | E5_audio_MERT_pooled_preview_p10 | no record | 130 | 0.745 | 0.705 | 0.785 |  |  | Amapiano:57;Neoperreo:23;Kyiv:30;Asian:7;Mahraganat:13 |
| n_wiki_langs | E5_audio_MERT_pooled_preview_p10 | 0 | 1 | 0.400 | 0.400 | 0.400 | 0 | 0 | Asian:1 |
| n_wiki_langs | E5_audio_MERT_pooled_preview_p10 | T1 (low) | 10 | 0.580 | 0.390 | 0.750 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_MERT_pooled_preview_p10 | T2 | 10 | 0.790 | 0.740 | 0.830 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:3 |
| n_wiki_langs | E5_audio_MERT_pooled_preview_p10 | T3 (high) | 11 | 0.373 | 0.227 | 0.527 | 9 | 62 | Neoperreo:2;Asian:8;Mahraganat:1 |
| n_wiki_langs | E5_tag_binary_E2_inventory_p10 | no record | 89 | 0.726 | 0.683 | 0.763 |  |  | Amapiano:43;Neoperreo:20;Kyiv:14;Asian:5;Mahraganat:7 |
| n_wiki_langs | E5_tag_binary_E2_inventory_p10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Asian:1 |
| n_wiki_langs | E5_tag_binary_E2_inventory_p10 | T1 (low) | 11 | 0.473 | 0.282 | 0.645 | 1 | 2 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E5_tag_binary_E2_inventory_p10 | T2 | 11 | 0.664 | 0.509 | 0.773 | 3 | 9 | Amapiano:4;Neoperreo:3;Asian:4 |
| n_wiki_langs | E5_tag_binary_E2_inventory_p10 | T3 (high) | 11 | 0.491 | 0.373 | 0.609 | 9 | 62 | Neoperreo:2;Asian:8;Mahraganat:1 |


## I. S4: Arabic-name matching (Mahraganat)


### I.1 Arabic names proposed by each panel model and accepted (>= 2 of 3)

| artist_id | name | id_status | accepted | deepseek-v4-pro | qwen4-max | grok-4.7 |
|---|---|---|---|---|---|---|
| MAH-014 | Oka W Ortega | not_found | أوكا و أورتيجا / أوكا وأورتيجا | أوكا و أورتيجا | أوكا وأورتيجا / اوكا و اورتيجا / أوكا و أورتيجا | أوكا وأورتيجا / أوكا و أورتيجا / أوكا وأورتيغا |
| MAH-007 | El Madfaagya | not_found | المدفعجية | المدفعجية | المدفعجية / المدفعجيه | المدفعجية / المدفعجيه |
| MAH-013 | Oka | candidate | أوكا | أوكا | أوكا / اوكا | أوكا |
| MAH-009 | Filo | candidate | فيلو | فيلو | فيلو | فيلو |
| MAH-004 | DJ Figo | candidate | دي جي فيجو | دي جي فيجو / ديجي فيجو | دي جي فيجو / دي جي فيغو / دي چي فيجو | دي جي فيجو / دى جى فيجو / فيجو |
| MAH-018 | Sadat | candidate | سادات / السادات | سادات / السادات | السادات / سادات | سادات |
| MAH-017 | Rozzma | candidate |  | رزمة | روزما |  |
| MAH-002 | Abyusif | not_found | أبيوسف | أبيوسف | أبيوسف / ابيوسف | أبيوسف / ابيوسف |
| MAH-006 | El Dakhlaweya | not_found | الدخلاوية | الدخلاوية | الدخلاوية / الدخلاويه | الدخلاوية / الدخلاويه |
| MAH-003 | Amr Haha | not_found | عمرو هاها | عمرو حاحا | عمرو هاها | عمرو ههه / عمرو هاها |
| MAH-019 | Wegz | confirmed | ويجز | ويجز | ويجز | ويجز |
| MAH-008 | El Sawareekh | not_found | الصواريخ | الصوايخ | الصواريخ | الصواريخ |
| MAH-016 | Ortega | candidate | أورتيجا | أورتيجا | أورتيجا / اورتيجا | أورتيجا |
| MAH-015 | Omar Kamal | confirmed | عمر كمال | عمر كمال | عمر كمال | عمر كمال |
| MAH-011 | Hassan Shakosh | confirmed | حسن شاكوش | حسن شاكوش | حسن شاكوش | حسن شاكوش |
| MAH-010 | Hamo Bika | candidate | حمو بيكا | حمو بيكا | حمو بيكا | حمو بيكا |
| MAH-001 | 3enba | candidate | عنبة | عنبة | عنبة | عنبة |
| MAH-012 | Mohamed Ramadan | confirmed | محمد رمضان | محمد رمضان | محمد رمضان | محمد رمضان |
| MAH-005 | DJ Totti | candidate | دي جي توتي | دي جي توتي | دي جي توتي / دي چي توتي / توتي | دي جي توتي / دى جى توتى |


### I.2 Matches found

| artist_id | name | arabic | source | id | matched_name | score |
|---|---|---|---|---|---|---|
| MAH-007 | El Madfaagya | المدفعجية | deezer | 144555342 | المدفعجية | 0 |
| MAH-013 | Oka | أوكا | deezer | 89562122 | اوكا | 10 |
| MAH-009 | Filo | فيلو | deezer | 89031512 | فيلو | 109 |
| MAH-018 | Sadat | سادات | musicbrainz | 4b4b2a15-5613-4428-b0d4-f3fc65d1979b | Sadat | 100 |
| MAH-018 | Sadat | سادات | deezer | 89032532 | سادات | 6 |
| MAH-018 | Sadat | السادات | deezer | 301055841 | السادات | 9 |
| MAH-002 | Abyusif | أبيوسف | musicbrainz | 4feec1b2-ac4f-48d7-8cea-a58520e2bd8e | ابيوسف | 100 |
| MAH-002 | Abyusif | أبيوسف | deezer | 50559092 | ابيوسف | 97 |
| MAH-006 | El Dakhlaweya | الدخلاوية | deezer | 252601892 | الدخلاويه | 0 |
| MAH-008 | El Sawareekh | الصواريخ | musicbrainz | 7d0f25ed-29a7-4827-add1-ce394c331d0e | الصواريخ | 100 |
| MAH-008 | El Sawareekh | الصواريخ | deezer | 160529422 | الصواريخ | 1 |
| MAH-016 | Ortega | أورتيجا | deezer | 89548102 | اورتيجا | 3 |
| MAH-015 | Omar Kamal | عمر كمال | musicbrainz | 76fdac06-c678-47ec-be6a-e1ed70eb3333 | عمر كمال | 100 |
| MAH-015 | Omar Kamal | عمر كمال | deezer | 86702742 | عمر كمال | 1330 |
| MAH-011 | Hassan Shakosh | حسن شاكوش | musicbrainz | a2ea4c03-7132-4044-a67c-43e6e9d35985 | حسن شاكوش | 100 |
| MAH-011 | Hassan Shakosh | حسن شاكوش | deezer | 71099802 | حسن شاكوش | 9210 |
| MAH-010 | Hamo Bika | حمو بيكا | musicbrainz | dd5a333e-377a-4c42-b8ca-56b18324e00c | حمو بيكا | 100 |
| MAH-010 | Hamo Bika | حمو بيكا | deezer | 89035712 | حمو بيكا | 1358 |
| MAH-001 | 3enba | عنبة | deezer | 88675362 | عنبه | 182 |
| MAH-012 | Mohamed Ramadan | محمد رمضان | musicbrainz | 53964800-5093-4e97-960b-16dcdd0a1710 | محمد رمضان | 100 |
| MAH-005 | DJ Totti | دي جي توتي | deezer | 167923197 | دي جي توتي | 3 |


### I.3 New MusicBrainz records

| artist_id | mbid | n_mb_tags | n_mb_genres | n_mb_relations | has_wikidata |
|---|---|---|---|---|---|
| MAH-018 | 4b4b2a15-5613-4428-b0d4-f3fc65d1979b | 0 | 0 | 3 | False |
| MAH-002 | 4feec1b2-ac4f-48d7-8cea-a58520e2bd8e | 7 | 2 | 4 | False |
| MAH-008 | 7d0f25ed-29a7-4827-add1-ce394c331d0e | 0 | 0 | 0 | False |
| MAH-015 | 76fdac06-c678-47ec-be6a-e1ed70eb3333 | 0 | 0 | 4 | False |
| MAH-011 | a2ea4c03-7132-4044-a67c-43e6e9d35985 | 0 | 0 | 4 | False |
| MAH-010 | dd5a333e-377a-4c42-b8ca-56b18324e00c | 0 | 0 | 5 | False |
| MAH-012 | 53964800-5093-4e97-960b-16dcdd0a1710 | 0 | 0 | 12 | True |


### I.4 Coverage before / after

| indicator | before | after | n |
|---|---|---|---|
| MBID | 4 | 8 | 19 |
| Deezer page | 8 | 15 | 19 |
| >=1 MB tag (new MBIDs) |  | 1 | 19 |
| >=1 MB genre (new MBIDs) |  | 1 | 19 |
| Wikidata (new MBIDs) |  | 1 | 19 |


## J. Master per-artist table (gold-A, 187)

One row per gold-A artist: identity, density, popularity, gold-B, E2, E3, E4 (mode b any-of-k: 1 / 0 / A = abstained), E5 precision@10.

| artist_id | name | case | id_status | n_mb_tags | n_mb_genres | n_mb_relations | n_wd_statements | n_wiki_langs | deezer_fans | lb_listeners | gold_b | gold_b_labels | E2_relevant | E2_failure | E3_hit5 | E4_claude_b | E4_gemini_b | E4_gpt_b | E4_mistral_b | E5_audio_CLAP_deezer | E5_audio_CLAP_itunes | E5_audio_MERT_deezer | E5_audio_MERT_itunes | E5_audio_MERT_pooled | E5_tag_binary_tags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMA-001 | 2Point1 | Amapiano | confirmed | 0 | 0 | 1 |  |  | 631 | 44 | labelled | amapiano |  | coarse |  | A | 1 | 1 | 0 | 0.800 | 1 | 1 | 1 | 1 | 1 |
| AMA-002 | 2wobunnies | Amapiano | candidate |  |  |  |  |  | 598 |  | labelled | amapiano |  | coarse |  | A | 1 | A | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-003 | Aymos | Amapiano | confirmed | 0 | 0 | 5 |  |  | 28927 | 162 | labelled | amapiano |  | coarse |  | A | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-004 | Babalwa M | Amapiano | candidate |  |  |  |  |  | 13474 |  | labelled | amapiano; popiano; private school piano |  | coarse |  | A | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-005 | Bassie | Amapiano | candidate |  |  |  |  |  | 1152 |  | labelled | amapiano |  | coarse |  | A | 1 | A | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-006 | Busta 929 | Amapiano | candidate |  |  |  |  |  | 54911 |  | labelled | Amapiano |  | coarse |  | A | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-007 | Ceeka RSA | Amapiano | confirmed | 0 | 0 | 2 |  |  | 1471 | 147 | labelled | amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.700 |
| AMA-008 | Ch'cco | Amapiano | confirmed | 0 | 0 | 7 |  |  | 7094 | 83 | labelled | Amapiano |  | coarse |  | A | 1 | 1 | 0 | 0.800 | 0.700 | 1 | 0.500 | 1 | 1 |
| AMA-009 | Costa Titch | Amapiano | candidate |  |  |  |  |  | 10230 |  | labelled | Hip hop; Amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 0 | 0.400 | 0 | 0.700 | 0 | 0.200 |
| AMA-010 | Cyfred | Amapiano | candidate |  |  |  |  |  | 658 |  | labelled | Bacardi; Amapiano |  | coarse |  | A | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-011 | Daliwonga | Amapiano | confirmed | 0 | 0 | 4 |  |  | 34755 | 178 | labelled | amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-012 | DBN Gogo | Amapiano | confirmed | 0 | 0 | 5 |  |  | 40387 | 343 | labelled | amapiano; Kwaito |  | coarse |  | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-013 | De Mthuda | Amapiano | confirmed | 1 | 1 | 5 |  |  | 55133 | 167 | labelled | Amapiano | Y |  |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-014 | DJ Jaivane | Amapiano | not_found |  |  |  |  |  | 4002 |  | labelled | Amapiano; Private school piano |  | absent |  | A | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-015 | DJ Maphorisa | Amapiano | confirmed | 5 | 5 | 19 | 39 | 7 | 227531 | 663 | labelled | house; gqom; amapiano; kwaito; afropop | Y |  | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| AMA-016 | DJ Stokie | Amapiano | confirmed | 0 | 0 | 1 |  |  | 25795 | 78 | labelled | amapiano |  | coarse |  | A | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-017 | DJ Tshegu | Amapiano | not_found |  |  |  |  |  | 85 |  | labelled | Amapiano |  | coarse |  | A | 1 | A | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-018 | Dlala Thukzin | Amapiano | confirmed | 4 | 3 | 8 | 17 | 1 | 12106 | 187 | labelled | afro tech; gqom; amapiano | Y |  |  | 1 | 1 | 1 | 1 | 0.900 | 1 | 0.800 | 0.700 | 0.700 | 1 |
| AMA-019 | Felo Le Tee | Amapiano | confirmed | 0 | 0 | 2 |  |  | 30608 | 122 | labelled | amapiano |  | coarse |  | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0.400 |
| AMA-020 | Focalistic | Amapiano | confirmed | 1 | 1 | 11 |  |  | 74603 | 213 | labelled | hip hop; amapiano | Y |  |  | 1 | 1 | 1 | 1 | 0.900 | 1 | 1 | 1 | 1 | 1 |
| AMA-021 | Gaba Cannal | Amapiano | candidate |  |  |  |  |  |  |  | labelled | Hip hop; House; Soulful house; Amapiano |  | absent |  | 0 | 1 | 1 | A | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-022 | HarryCane | Amapiano | confirmed | 0 | 0 | 0 |  |  | 854 | 16 | labelled | Amapiano |  | coarse |  | A | 1 | A | A | 0.600 | 1 | 0.900 | 1 | 1 | 1 |
| AMA-023 | Juls | Amapiano | confirmed | 1 | 1 | 20 | 12 | 2 | 8100 | 1121 | labelled | Afrobeats; Amapiano |  | coarse |  | 0 | 1 | 0 | 0 | 0.600 | 1 | 0.100 | 0.700 | 0.400 | 0 |
| AMA-024 | Kabza De Small | Amapiano | confirmed | 1 | 1 | 15 | 31 | 5 | 226701 | 409 | labelled | House; EDM; amapiano | Y |  |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-025 | Kamo Mphela | Amapiano | candidate |  |  |  |  |  | 16991 |  | labelled | Gqom; amapiano; Kwaito; Pantsula |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-026 | Kelvin Momo | Amapiano | confirmed | 0 | 0 | 4 |  |  | 35638 | 248 | labelled | amapiano; private school piano |  | coarse |  | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-027 | Khalil Harrison | Amapiano | candidate |  |  |  |  |  | 3446 |  | labelled | amapiano |  | coarse |  | A | 1 | A | A | 0.200 | 1 | 0.900 | 1 | 1 | 0.600 |
| AMA-028 | King Monada | Amapiano | candidate |  |  |  |  |  | 13141 |  | labelled | amapiano |  | absent |  | 0 | 0 | 0 | 0 | 0.200 | 0.200 | 0 | 0 | 0 | 0 |
| AMA-029 | KMAT | Amapiano | candidate |  |  |  |  |  |  |  | labelled | amapiano |  | absent |  | A | 1 | A | 0 | 0.300 | 1 | 1 | 1 | 1 | 0 |
| AMA-030 | Kwiish SA | Amapiano | not_found |  |  |  |  |  | 9410 |  | labelled | Amapiano |  | absent |  | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-031 | Lady Amar | Amapiano | confirmed | 0 | 0 | 0 |  |  | 592 | 55 | labelled | House; Amapiano |  | absent |  | A | 1 | A | A | 1 | 1 | 1 | 0.700 | 0.800 | 0 |
| AMA-032 | Major League DJz | Amapiano | candidate |  |  |  |  |  |  |  | labelled | amapiano |  | absent |  | 1 | 1 | 1 | 1 | 0.400 | 1 | 0.900 | 1 | 1 | 0 |
| AMA-033 | Mas Musiq | Amapiano | confirmed | 0 | 0 | 7 |  |  | 43794 | 123 | labelled | amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-034 | MaWhoo | Amapiano | confirmed | 0 | 0 | 6 |  |  | 8319 | 129 | labelled | Maskandi; Amapiano |  | coarse |  | A | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-035 | Megadrumz | Amapiano | confirmed | 0 | 0 | 1 |  |  | 147 | 3 | labelled | amapiano |  | absent |  | A | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-036 | Mellow | Amapiano | candidate |  |  |  |  |  | 33085 |  | labelled | Bacardi house; Amapiano; New Age Bacardi |  | coarse |  | A | 0 | A | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-037 | MFR Souls | Amapiano | confirmed | 0 | 0 | 10 |  |  | 45169 | 109 | labelled | House; amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-038 | Mr JazziQ | Amapiano | candidate |  |  |  |  |  | 71083 |  | labelled | Amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-039 | Mr Pilato | Amapiano | confirmed | 0 | 0 | 2 |  |  | 775 |  | labelled | Hip hop; Amapiano |  | coarse |  | A | 1 | A | 0 | 1 | 1 | 1 | 0.900 | 1 | 1 |
| AMA-040 | Murumba Pitch | Amapiano | candidate |  |  |  |  |  | 5857 |  | labelled | amapiano |  | absent |  | A | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-041 | Myztro | Amapiano | candidate |  |  |  |  |  | 10753 |  | labelled | Amapiano |  | coarse |  | A | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-042 | Ntate Stunna | Amapiano | candidate |  |  |  |  |  | 3433 |  | labelled | amapiano |  | coarse |  | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-043 | Oscar Mbo | Amapiano | candidate |  |  |  |  |  | 7833 |  | labelled | deep tech; nu jazz; lounge music; house; broken beat; deep house |  | coarse |  | 0 | 0 | 0 | 0 | 1 | 1 | 0.800 | 0.800 | 0.800 | 0.700 |
| AMA-044 | Oskido | Amapiano | candidate |  |  |  |  |  | 27224 |  | labelled | House; Afro-house; Amapiano; Kwaito |  | coarse |  | 0 | 1 | 0 | 0 | 0.900 | 1 | 1 | 1 | 1 | 0.400 |
| AMA-045 | Pabi Cooper | Amapiano | confirmed | 0 | 0 | 4 |  |  | 9519 | 55 | labelled | amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-046 | Pcee | Amapiano | confirmed | 0 | 0 | 2 |  |  | 2310 | 120 | labelled | Hip hop; Amapiano; Kwaito |  | coarse |  | 1 | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-047 | Royal Musiq | Amapiano | candidate |  |  |  |  |  | 1811 |  | labelled | Amapiano |  | coarse |  | A | 1 | A | A | 1 | 1 | 0.900 | 1 | 1 | 1 |
| AMA-048 | Sam Deep | Amapiano | candidate |  |  |  |  |  | 6131 |  | labelled | amapiano |  | absent |  | A | 1 | 1 | A | 1 | 1 | 1 | 0.300 | 0.800 | 0 |
| AMA-049 | Samthing Soweto | Amapiano | confirmed | 1 | 1 | 14 | 24 | 2 | 93538 | 348 | labelled | Amapiano | Y |  |  | 1 | 1 | 1 | 1 | 0.900 | 0.900 | 0 | 0.300 | 0.100 | 0.500 |
| AMA-050 | Scorpion Kings | Amapiano | not_found |  |  |  |  |  |  |  | labelled | house; amapiano |  | absent |  | 1 | 1 | 1 | A | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-051 | Scotts Maphuma | Amapiano | candidate |  |  |  |  |  | 5803 |  | labelled | Amapiano; Kwaito |  | coarse |  | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-052 | Semi Tee | Amapiano | candidate |  |  |  |  |  |  |  | labelled | amapiano |  | absent |  | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| AMA-053 | Sfarzo Rtee | Amapiano | candidate |  |  |  |  |  | 477 |  | labelled | amapiano |  | coarse |  | A | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-054 | Sha Sha | Amapiano | candidate |  |  |  |  |  | 52690 |  | labelled | Amapiano |  | coarse |  | A | 1 | A | 0 | 1 | 1 | 1 | 1 | 1 | 0.800 |
| AMA-055 | Shakes | Amapiano | confirmed | 0 | 0 | 4 |  |  | 2190 | 95 | labelled | amapiano |  | coarse |  | A | A | 0 | A | 1 | 1 | 0.900 | 0.900 | 0.900 | 1 |
| AMA-056 | Shaunmusiq | Amapiano | candidate |  |  |  |  |  | 1629 |  | labelled | Amapiano |  | coarse |  | 1 | 1 | 1 | A | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-057 | Sho Madjozi | Amapiano | candidate |  |  |  |  |  | 71872 |  | labelled | Hip hop; Gqom; Amapiano; Kwaito |  | coarse |  | 1 | 1 | 0 | 0 | 0.300 | 0.700 | 0.300 | 0.700 | 0.600 | 1 |
| AMA-058 | Soweto's Finest | Amapiano | not_found |  |  |  |  |  | 857 |  | labelled | Amapiano; Isbhujwa |  | absent |  | A | 1 | 1 | A | 0.800 | 0.800 | 1 | 0.900 | 1 | 0 |
| AMA-059 | Stixx | Amapiano | candidate |  |  |  |  |  | 2514 |  | labelled | Amapiano |  | absent |  | A | 1 | A | A | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-060 | TeepeeMassoxs | Amapiano | candidate |  |  |  |  |  | 21 |  | labelled | Amapiano |  | absent |  | A | A | A | A | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-061 | TitoM | Amapiano | confirmed | 0 | 0 | 5 | 18 | 2 | 3596 | 310 | labelled | amapiano |  | colliding |  | A | 0 | 1 | A | 0.800 | 1 | 1 | 1 | 1 | 1 |
| AMA-062 | TNK MusiQ | Amapiano | candidate |  |  |  |  |  | 1752 |  | labelled | Amapiano |  | absent |  | A | 1 | A | A | 1 | 1 | 1 | 1 | 1 | 0 |
| AMA-063 | Tyler ICU | Amapiano | confirmed | 0 | 0 | 5 |  |  | 47238 | 253 | labelled | amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.600 |
| AMA-064 | uLazi | Amapiano | not_found |  |  |  |  |  | 438 |  | labelled | amapiano |  | absent |  | A | 1 | 1 | 1 | 0.900 | 1 | 1 | 1 | 1 | 0 |
| AMA-065 | Uncle Waffles | Amapiano | confirmed | 0 | 0 | 10 | 37 | 7 | 13083 | 259 | labelled | amapiano; Afropop | Y |  |  | 1 | 1 | 1 | 1 | 1 | 0.900 | 0.900 | 0.900 | 0.900 | 0.100 |
| AMA-066 | Vigro Deep | Amapiano | confirmed | 0 | 0 | 5 |  |  | 37117 | 144 | labelled | Techno; House; Amapiano |  | coarse |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-067 | Young Stunna | Amapiano | confirmed | 0 | 0 | 3 |  |  | 35339 | 322 | labelled | hip-hop; Amapiano |  | coarse |  | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| AMA-068 | Zee Nxumalo | Amapiano | confirmed | 1 | 1 | 5 | 14 | 6 | 4084 | 103 | labelled | amapiano | Y |  |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ASI-001 | 4 Hero | Asian Underground | confirmed | 8 | 6 | 20 | 49 | 9 | 6373 | 42458 | uncertain |  |  |  |  | 0 | 0 | 0 | A | 0.700 | 0.900 | 0.800 | 0.500 | 0.700 | 0.300 |
| ASI-002 | A. R. Rahman | Asian Underground | confirmed | 7 | 3 | 77 | 283 | 62 | 10460 | 8158 | labelled | World music; Film score; Filmi; Electronic music | Y |  | Y | 1 | 1 | 1 | A | 0.400 | 0.200 | 0.400 | 0.300 | 0.300 | 0.800 |
| ASI-003 | Amar | Asian Underground | confirmed | 0 | 0 | 4 | 23 | 3 |  | 4997 | labelled | UK garage; Asian underground; Electronic |  | coarse |  | A | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0.300 |
| ASI-004 | Ananda Shankar | Asian Underground | confirmed | 2 | 2 | 15 | 51 | 13 | 20117 | 16657 | labelled | Asian Underground |  | colliding |  | 0 | 0 | 0 | 0 | 0.600 | 0.900 | 0.700 | 0.500 | 0.700 | 0.700 |
| ASI-005 | Apache Indian | Asian Underground | confirmed | 0 | 0 | 20 | 60 | 9 | 13504 | 9631 | labelled | Asian Underground |  | colliding |  | 0 | 1 | 1 | 0 | 0.100 | 0.200 | 0 | 0 | 0 | 0.300 |
| ASI-006 | Asian Dub Foundation | Asian Underground | confirmed | 2 | 2 | 48 | 56 | 24 | 52675 | 66249 | labelled | drum and bass; Asian Underground; dub; Ragga jungle |  | colliding | Y | 1 | 1 | 1 | 1 | 0.400 | 1 | 0.600 | 0.400 | 0.600 | 0.100 |
| ASI-007 | Badmarsh | Asian Underground | confirmed | 0 | 0 | 12 | 19 | 2 | 3405 | 20121 | labelled | Hip hop; Indian classical music; drum and bass; Asian Underground; electronic dance music |  | coarse | Y | 1 | 1 | 1 | 0 | 0.600 | 0.700 | 0.600 | 0.600 | 0.600 | 0 |
| ASI-008 | Bandish Projekt | Asian Underground | candidate |  |  |  |  |  | 291 |  | labelled | electronic folk; Drum and bass; Asian Underground; Dubstep; EDM; Indian electronic |  | coarse |  | A | 1 | 1 | 0 | 0.200 | 0 | 0 | 0 | 0 | 0.400 |
| ASI-009 | Black Star Liner | Asian Underground | confirmed | 9 | 7 | 5 | 15 | 1 | 342 | 3804 | labelled | Asian Underground; dub; dance music |  | colliding | Y | 1 | 1 | 0 | 0 | 0.600 | 0.800 | 0.500 | 0.400 | 0.400 | 0.300 |
| ASI-010 | DJ Vix | Asian Underground | confirmed | 0 | 0 | 10 | 18 | 0 | 644 | 63 | labelled | UK Asian music |  | coarse |  | A | 0 | A | A | 0.500 | 0.100 | 0.500 | 0.100 | 0.400 | 0 |
| ASI-011 | Dum Dum Project | Asian Underground | confirmed | 0 | 0 | 2 |  |  | 139 | 1511 | labelled | synth-funk; Bollywood |  | coarse |  | A | 0 | A | A | 0.400 | 0.400 | 0.200 | 0.300 | 0.300 | 0 |
| ASI-012 | Equal I | Asian Underground | confirmed | 0 | 0 | 1 |  |  |  | 759 | uncertain |  |  |  |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-013 | Fun-Da-Mental | Asian Underground | confirmed | 5 | 4 | 21 | 26 | 3 | 372 | 4989 | labelled | hip-hop; Asian Underground; ethno-techno; World fusion; Qawwali; Electronica | Y |  | Y | 1 | 1 | 1 | 1 | 0.400 | 1 | 0.600 | 0.400 | 0.500 | 0.400 |
| ASI-014 | Future Soundz of India | Asian Underground | confirmed | 0 | 0 | 2 |  |  |  | 1283 | uncertain |  |  |  |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-015 | Jay Sean | Asian Underground | confirmed | 9 | 8 | 35 | 108 | 36 | 503868 | 54458 | labelled | Hip hop; Asian Underground; Contemporary R&B; Bhangra; Bhangra-R&B fusion |  | colliding | Y | 0 | 0 | 0 | A | 0 | 0.100 | 0 | 0 | 0 | 0.400 |
| ASI-016 | Joi | Asian Underground | confirmed | 1 | 0 | 11 | 19 | 1 | 831 | 3726 | labelled | techno; Asian Underground; Dub; dance music |  | coarse |  | 1 | 1 | A | A | 0.400 | 0.500 | 0.400 | 0.400 | 0.400 | 0 |
| ASI-017 | Juttla | Asian Underground | confirmed | 0 | 0 | 3 |  |  |  | 150 | labelled | funk; drum and bass; house; reggae |  | absent |  | A | 0 | 0 | A | 0.100 | 0.900 | 0.300 | 0.400 | 0.200 | 0 |
| ASI-018 | Kingsuk Biswas | Asian Underground | confirmed | 0 | 0 | 4 |  |  |  | 1251 | labelled | drum and bass; Asian Underground; breakbeat; electronic |  | absent |  | A | 1 | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-019 | M.I.A. | Asian Underground | confirmed | 29 | 25 | 87 | 164 | 50 | 370006 | 252779 | labelled | Asian Underground |  | colliding |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.300 |
| ASI-020 | Mo Magic | Asian Underground | confirmed | 0 | 0 | 4 |  |  |  | 443 | labelled | Asian Underground |  | absent |  | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-021 | Nitin Sawhney | Asian Underground | confirmed | 14 | 6 | 33 | 94 | 9 | 18986 | 60024 | labelled | hip-hop; Drum and bass; Asian Underground; Electronica; Jazz; Flamenco | Y |  | Y | 1 | 1 | 1 | 1 | 0 | 0.400 | 0.400 | 0.300 | 0.300 | 0.500 |
| ASI-022 | Osmani Soundz | Asian Underground | confirmed | 0 | 0 | 4 |  |  |  | 1156 | uncertain |  |  |  |  | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASI-023 | Panjabi MC | Asian Underground | confirmed | 6 | 3 | 27 | 72 | 15 | 13057 | 31766 | labelled | jungle; Asian Underground; bhangra |  | colliding |  | 1 | 1 | 0 | 0 | 0.100 | 0.200 | 0.400 | 0.300 | 0.400 | 0.700 |
| ASI-024 | Ravi Harris And The Prophets | Asian Underground | confirmed | 0 | 0 | 2 |  |  |  | 987 | labelled | Asian Underground |  | absent |  | A | A | A | A | 0.300 | 0 | 0.400 | 0 | 0.400 | 0 |
| ASI-025 | Rishi Rich | Asian Underground | confirmed | 1 | 0 | 3 |  |  | 2965 | 1784 | labelled | Asian Underground; Bhangra; Asian-R&B fusion |  | colliding |  | 1 | 1 | 1 | 1 | 0 | 0.100 | 0 | 0 | 0 | 0.600 |
| ASI-026 | State of Bengal | Asian Underground | confirmed | 1 | 0 | 9 | 34 | 4 | 400 | 5477 | labelled | jungle; drum and bass; Asian Underground; Electronic |  | colliding |  | 1 | 1 | 1 | 1 | 0.500 | 0.900 | 0.600 | 0.500 | 0.600 | 0.300 |
| ASI-027 | Swami | Asian Underground | confirmed | 2 | 1 | 9 | 17 | 1 |  | 999 | labelled | world music; bhangra; electronic music; British bhangra |  | colliding |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.200 |
| ASI-028 | Talvin Singh | Asian Underground | confirmed | 0 | 0 | 2 |  |  | 5503 | 185 | labelled | Indian classical music; Drum and bass; Ambient; Asian Underground; Trip hop |  | coarse |  | 1 | 1 | 1 | 1 | 0.600 | 0.600 | 0.600 | 0.500 | 0.600 | 0.600 |
| ASI-029 | TJ Rehmi | Asian Underground | confirmed | 2 | 1 | 10 |  |  | 351 | 5569 | labelled | Asian Underground |  | colliding |  | A | 1 | A | A | 0.400 | 0.700 | 0.700 | 0.700 | 0.600 | 0.100 |
| ASI-030 | Uzma | Asian Underground | confirmed | 0 | 0 | 1 |  |  |  | 436 | labelled | Asian Underground |  | absent |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-001 | Andriy Kostyukov | Kyiv | confirmed | 0 | 0 | 1 |  |  |  | 6 | uncertain |  |  |  |  | A | A | A | A | 1 | 1 | 0.400 | 0.500 | 0.400 | 0 |
| KYI-002 | Biøs | Kyiv | confirmed | 0 | 0 | 1 |  |  |  | 1 | uncertain |  |  |  |  | A | A | 0 | A | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-003 | Bodro | Kyiv | confirmed | 0 | 0 | 1 |  |  | 12 | 4 | uncertain |  |  |  |  | A | A | A | A | 0.700 | 0.900 | 0.600 | 0.200 | 0.200 | 0.100 |
| KYI-004 | Borys | Kyiv | candidate |  |  |  |  |  |  |  | uncertain |  |  |  |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-005 | Chaosy | Kyiv | confirmed | 0 | 0 | 1 |  |  |  | 2 | uncertain |  |  |  |  | A | A | A | 0 | 0 | 1 | 0 | 0.700 | 0.700 | 0 |
| KYI-006 | D.Dan | Kyiv | confirmed | 0 | 0 | 7 |  |  | 593 | 301 | uncertain |  |  |  |  | A | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0.300 |
| KYI-007 | Demian Feriy | Kyiv | confirmed | 0 | 0 | 4 |  |  |  | 2 | labelled | Experimental; Electronica |  | absent |  | A | A | A | 0 | 0.100 | 0.700 | 0.200 | 0.100 | 0.100 | 0 |
| KYI-008 | Distortion (UA) | Kyiv | confirmed | 0 | 0 | 5 |  |  |  | 4 | uncertain |  |  |  |  | A | A | A | 0 | 0.600 | 0.800 | 0.700 | 0.600 | 0.700 | 0 |
| KYI-009 | DJ Tool | Kyiv | confirmed | 1 | 1 | 8 |  |  | 184 | 5 | labelled | Trance; Techno; Electro; Acid; EBM; Tech House |  | coarse | Y | A | 0 | A | A | 1 | 1 | 1 | 1 | 1 | 0.500 |
| KYI-010 | Ezy | Kyiv | confirmed | 0 | 0 | 3 |  |  |  | 4 | uncertain |  |  |  |  | A | A | A | A | 1 | 1 | 1 | 0.900 | 1 | 0 |
| KYI-011 | Gael | Kyiv | confirmed | 0 | 0 | 11 |  |  | 1229 | 796 | labelled | techno; Industrial techno; Industrial; Kyiv queer scene |  | coarse |  | A | A | A | A | 0.400 | 0.500 | 0.300 | 0.300 | 0.300 | 0 |
| KYI-012 | Hanna Svirska | Kyiv | confirmed | 0 | 0 | 6 |  |  |  | 9 | labelled | ambient |  | absent |  | A | A | A | A | 0.400 | 0.700 | 0.100 | 0.100 | 0.100 | 0 |
| KYI-013 | Incorrect Waves | Kyiv | confirmed | 0 | 0 | 9 |  |  |  | 4 | labelled | techno |  | absent |  | A | A | A | 0 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0 |
| KYI-014 | John Object | Kyiv | confirmed | 0 | 0 | 6 |  |  | 18 | 63 | labelled | Electronic |  | coarse |  | A | 0 | A | 0 | 0.200 | 0.500 | 0.100 | 0.100 | 0.100 | 0.600 |
| KYI-015 | Julia Govor | Kyiv | confirmed | 1 | 1 | 14 |  |  |  | 86 | uncertain |  |  |  |  | 0 | 0 | 0 | A | 1 | 1 | 1 | 0.900 | 1 | 0.300 |
| KYI-016 | Katarina Gryvul | Kyiv | confirmed | 0 | 0 | 5 |  |  | 104 | 61 | uncertain |  |  |  |  | 0 | 0 | 0 | 0 | 0.100 | 0.500 | 0.100 | 0.200 | 0.200 | 0.300 |
| KYI-017 | Koloah | Kyiv | candidate |  |  |  |  |  |  |  | labelled | post-dubstep; jungle; trip-hop; electro; Ukrainian electronic scene |  | absent |  | A | 0 | 0 | A | 0 | 0.800 | 0 | 0.500 | 0.500 | 0 |
| KYI-018 | Lectromagnetique | Kyiv | candidate |  |  |  |  |  |  |  | labelled | techno; acid; dark electro; electronic; electro |  | absent |  | A | 1 | A | A | 1 | 1 | 0.800 | 0.800 | 0.800 | 0 |
| KYI-019 | Lostlojic | Kyiv | confirmed | 0 | 0 | 6 |  |  |  | 772 | uncertain |  |  |  |  | A | 0 | A | 0 | 0.900 | 1 | 0.500 | 0.400 | 0.700 | 0 |
| KYI-020 | Louwave | Kyiv | confirmed | 0 | 0 | 5 |  |  |  | 8 | uncertain |  |  |  |  | A | 0 | A | 0 | 0.800 | 1 | 0.900 | 0.800 | 0.800 | 0 |
| KYI-021 | Maryana Klochko | Kyiv | confirmed | 0 | 0 | 5 |  |  | 53 | 34 | uncertain |  |  |  |  | A | 0 | A | 0 | 0.400 | 0.800 | 0.400 | 0.200 | 0.200 | 0.300 |
| KYI-022 | Nastya Vogan | Kyiv | confirmed | 1 | 1 | 5 |  |  | 51 | 9 | labelled | Techno; Industrial |  | coarse | Y | A | 1 | A | 1 | 0.800 | 0.900 | 1 | 0.900 | 0.900 | 0.700 |
| KYI-023 | Oleksii Podat | Kyiv | candidate |  |  |  |  |  | 29 |  | labelled | ambient; power electronics; drone; noise |  | coarse |  | A | 0 | A | A | 0.500 | 0.900 | 0.600 | 0.300 | 0.600 | 0.300 |
| KYI-024 | Omon Breaker | Kyiv | confirmed | 0 | 0 | 8 |  |  |  | 43 | labelled | Techno; EBM; Industrial |  | absent |  | A | 1 | A | 1 | 1 | 1 | 1 | 0.700 | 0.900 | 0 |
| KYI-025 | Poly Chain | Kyiv | candidate |  |  |  |  |  |  |  | uncertain |  |  |  |  | A | 0 | A | 0 | 0.900 | 1 | 0.400 | 0.300 | 0.300 | 0 |
| KYI-026 | Potreba | Kyiv | candidate |  |  |  |  |  |  |  | uncertain |  |  |  |  | A | A | A | A | 0 | 1 | 0 | 0.500 | 0.400 | 0 |
| KYI-027 | Radiant Futur | Kyiv | candidate |  |  |  |  |  |  |  | uncertain |  |  |  |  | A | A | A | A | 0.400 | 1 | 0.500 | 0.600 | 0.600 | 0 |
| KYI-028 | Recid | Kyiv | confirmed | 1 | 1 | 5 |  |  | 35 | 10 | labelled | Techno |  | coarse | Y | A | A | A | A | 1 | 1 | 1 | 1 | 1 | 0.700 |
| KYI-029 | Spekulant | Kyiv | confirmed | 0 | 0 | 1 |  |  |  |  | uncertain |  |  |  |  | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| KYI-030 | Stanislav Tolkachev | Kyiv | confirmed | 0 | 0 | 7 |  |  | 511 | 428 | uncertain |  |  |  |  | A | 0 | 0 | 0 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0.300 |
| KYI-031 | Tofudj | Kyiv | candidate |  |  |  |  |  |  |  | labelled | Experimental; Ambient; Electronica |  | absent |  | A | A | A | A | 0.600 | 0.900 | 0.200 | 0.300 | 0.200 | 0 |
| KYI-032 | Ujif Notfound | Kyiv | confirmed | 0 | 0 | 5 |  |  | 0 | 19 | labelled | Electroacoustic; Experimental; Electronic; Leftfield Techno |  | coarse |  | A | 0 | A | 0 | 0.600 | 0.900 | 0.600 | 0.600 | 0.600 | 0.100 |
| KYI-033 | Voin Oruwu | Kyiv | confirmed | 0 | 0 | 7 |  |  | 72 | 26 | labelled | Trance; Techno; Cxema |  | coarse |  | A | 0 | A | 0 | 1 | 1 | 0.700 | 0.600 | 0.700 | 0.600 |
| KYI-034 | Wulffius | Kyiv | candidate |  |  |  |  |  |  |  | uncertain |  |  |  |  | A | 0 | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-001 | 3enba | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | hip-hop; Mahraganat |  | absent |  | A | 1 | 0 | 0 | 0.400 | 0 | 0.500 | 0 | 0.500 | 0 |
| MAH-002 | Abyusif | Mahraganat | not_found |  |  |  |  |  | 174446 |  | labelled | Hip hop; trap; Egyptian hip hop |  | coarse |  | A | 1 | 1 | A | 0.200 | 0.400 | 0.300 | 0.300 | 0.300 | 0.200 |
| MAH-003 | Amr Haha | Mahraganat | not_found |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | 1 | A | 0 | 0 | 0 | 0 | 0.100 | 0 | 0 |
| MAH-004 | DJ Figo | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | Shaabi; Mahraganat |  | absent |  | A | 1 | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-005 | DJ Totti | Mahraganat | candidate |  |  |  |  |  | 23419 |  | uncertain |  |  |  |  | A | A | A | 0 | 0.100 | 0.100 | 0.200 | 0.200 | 0.200 | 0.100 |
| MAH-006 | El Dakhlaweya | Mahraganat | not_found |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | 1 | 1 | 0 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0 |
| MAH-007 | El Madfaagya | Mahraganat | not_found |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | 1 | A | 0 | 0 | 0.600 | 0 | 0.600 | 0.700 | 0 |
| MAH-008 | El Sawareekh | Mahraganat | not_found |  |  |  |  |  | 89401 |  | labelled | Shaabi; Mahraganat |  | coarse |  | A | 1 | A | 0 | 0.600 | 0.500 | 0.600 | 0.600 | 0.600 | 0.100 |
| MAH-009 | Filo | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-010 | Hamo Bika | Mahraganat | candidate |  |  |  |  |  | 503350 |  | labelled | Mahraganat |  | coarse |  | 1 | 1 | A | A | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0.300 |
| MAH-011 | Hassan Shakosh | Mahraganat | confirmed | 0 | 0 | 5 |  |  | 318302 | 109 | labelled | Mahraganat |  | coarse |  | 1 | 1 | 1 | 1 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0.300 |
| MAH-012 | Mohamed Ramadan | Mahraganat | confirmed | 0 | 0 | 14 | 49 | 16 | 516649 | 381 | labelled | Rap; Mahraganat; Khaleeji |  | coarse |  | 1 | 1 | 1 | 1 | 0.300 | 0.600 | 0.400 | 0.400 | 0.400 | 0.100 |
| MAH-013 | Oka | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | 0 | A | A | 0.600 | 0 | 0.800 | 0 | 0.700 | 0 |
| MAH-014 | Oka W Ortega | Mahraganat | not_found |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-015 | Omar Kamal | Mahraganat | confirmed | 0 | 0 | 4 |  |  | 153509 | 108 | labelled | Mahraganat |  | coarse |  | 0 | 1 | 1 | 0 | 0.500 | 0.600 | 0.600 | 0.600 | 0.600 | 0.300 |
| MAH-016 | Ortega | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | Mahraganat |  | absent |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-017 | Rozzma | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | shaabi; garage; Electro chaabi; rave bass |  | absent |  | A | 1 | A | A | 0.200 | 0 | 0 | 0 | 0 | 0 |
| MAH-018 | Sadat | Mahraganat | candidate |  |  |  |  |  |  |  | labelled | shaabi; mahraganat |  | absent |  | A | 1 | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| MAH-019 | Wegz | Mahraganat | confirmed | 0 | 0 | 7 |  |  | 3045 | 261 | labelled | Shaabi; Mahraganat; Trap; Arabic hip hop; Egyptian trap |  | coarse |  | 1 | 1 | 1 | 1 | 0.200 | 0.400 | 0.400 | 0.400 | 0.400 | 0.300 |
| NEO-001 | Arca | Neoperreo | confirmed | 33 | 20 | 55 | 120 | 26 | 44789 | 8695 | labelled | Experimental; industrial; Noise; deconstructed club; neoperreo; Electronic | Y |  | Y | 1 | 1 | 1 | 1 | 0.800 | 0.900 | 0.600 | 0.200 | 0.400 | 0.800 |
| NEO-002 | Bad Gyal | Neoperreo | confirmed | 4 | 4 | 27 | 94 | 19 | 107259 | 2374 | labelled | neoperreo | Y |  |  | 1 | 1 | 1 | 1 | 0.700 | 1 | 0.800 | 0.500 | 0.600 | 0.900 |
| NEO-003 | Bellakath | Neoperreo | confirmed | 2 | 1 | 9 | 45 | 2 | 30997 | 644 | labelled | reggaeton; neoperreo | Y |  | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.900 | 1 | 1 |
| NEO-004 | Charly Gynn | Neoperreo | candidate |  |  |  |  |  | 225 |  | labelled | reggaeton; neoperreo; Chilango reggaeton; perreo |  | coarse |  | A | 1 | A | A | 1 | 0 | 1 | 0 | 1 | 0.900 |
| NEO-005 | cherry chola | Neoperreo | confirmed | 0 | 0 | 6 |  |  | 109 | 401 | labelled | Reggaeton; Neoperreo |  | coarse |  | A | A | A | 0 | 1 | 1 | 0.900 | 0.800 | 0.900 | 0.900 |
| NEO-006 | Chico Sonido | Neoperreo | confirmed | 0 | 0 | 4 |  |  | 432 | 165 | labelled | neoperreo |  | coarse |  | 0 | 0 | 0 | 0 | 1 | 0.900 | 0.900 | 0.800 | 0.800 | 1 |
| NEO-007 | Dinamarca | Neoperreo | confirmed | 0 | 0 | 13 |  |  | 1712 | 994 | labelled | reggaeton; Dancehall; Deconstructed club; neoperreo |  | coarse |  | A | 1 | 0 | A | 0.900 | 0.900 | 0.700 | 0.500 | 0.700 | 0.900 |
| NEO-008 | DJ Sustancia | Neoperreo | confirmed | 0 | 0 | 4 |  |  | 104 | 93 | labelled | neoperreo |  | coarse |  | A | A | A | 0 | 1 | 1 | 0.900 | 0.400 | 0.900 | 0.900 |
| NEO-009 | El Plvybxy | Neoperreo | candidate |  |  |  |  |  | 58 |  | labelled | Neoperreo |  | coarse |  | A | A | A | A | 0.600 | 0.700 | 0.300 | 0.300 | 0.400 | 0.900 |
| NEO-010 | Florentino | Neoperreo | confirmed | 0 | 0 | 8 |  |  | 508 | 347 | labelled | techno; baile funk; reggaeton; dancehall; neoperreo |  | coarse |  | A | 1 | 0 | 0 | 1 | 0.900 | 0.600 | 0.600 | 0.600 | 0.800 |
| NEO-011 | Isabella Lovestory | Neoperreo | confirmed | 0 | 0 | 18 | 33 | 4 | 3817 | 2050 | labelled | reggaeton; pop; neoperreo; perreo-pop | Y |  | Y | 1 | 1 | 0 | A | 1 | 1 | 0.900 | 0.800 | 0.900 | 0.900 |
| NEO-012 | Jace Kimura | Neoperreo | not_found |  |  |  |  |  |  |  | labelled | reggaeton; neoperreo |  | absent |  | A | A | A | A | 0.300 | 0 | 0.500 | 0 | 0.400 | 0 |
| NEO-013 | Jamez Manuel | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | neoperreo |  | absent |  | A | 1 | A | A | 0.900 | 0 | 0.900 | 0 | 0.900 | 0 |
| NEO-014 | Kelman Duran | Neoperreo | confirmed | 0 | 0 | 12 | 10 | 2 | 311 | 274 | labelled | deconstructed club; neoperreo | Y |  |  | 1 | 1 | 1 | 0 | 0.300 | 0.400 | 0.200 | 0.300 | 0.200 | 0.300 |
| NEO-015 | Khaled | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | rap; reggaeton; trap |  | absent |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-016 | King Doudou | Neoperreo | candidate |  |  |  |  |  | 1562 |  | labelled | digital cumbia; cumbia villera; dembow; baile funk; reggaeton; neoperreo |  | coarse |  | A | 1 | 0 | A | 1 | 1 | 0.900 | 0.900 | 1 | 1 |
| NEO-017 | La Favi | Neoperreo | confirmed | 14 | 14 | 4 |  |  | 838 | 343 | labelled | progressive R&B; dembow; reggaeton; Latin trap; neoperreo | Y |  | Y | 1 | 1 | 1 | 1 | 1 | 1 | 0.900 | 0.800 | 0.800 | 1 |
| NEO-018 | La Goony Chonga | Neoperreo | confirmed | 0 | 0 | 13 | 21 | 4 | 2000 | 439 | labelled | hip hop; reggaeton; Latin trap; neoperreo | Y |  | Y | A | 1 | 0 | 0 | 0.800 | 0.900 | 0.800 | 0.800 | 0.800 | 1 |
| NEO-019 | La Zowi | Neoperreo | confirmed | 0 | 0 | 11 |  |  | 6476 | 843 | labelled | reggaeton; trap; Spanish trap; neoperreo |  | coarse |  | 0 | 1 | 0 | 0 | 0.900 | 1 | 0.800 | 0.800 | 0.700 | 0.900 |
| NEO-020 | lila sky | Neoperreo | confirmed | 0 | 0 | 1 |  |  | 158 | 20 | labelled | neoperreo |  | coarse |  | A | A | A | 0 | 0.900 | 1 | 0.900 | 0.800 | 0.900 | 0.900 |
| NEO-021 | Lizz | Neoperreo | confirmed | 0 | 0 | 10 |  |  | 802 | 113 | labelled | Neoperreo |  | coarse |  | A | A | A | A | 1 | 1 | 0.900 | 0.600 | 0.900 | 0.700 |
| NEO-022 | MC Buzz | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | reggaeton; trap; neoperreo |  | absent |  | A | A | A | A | 0.700 | 0.800 | 0.700 | 0.300 | 0.600 | 0 |
| NEO-023 | Ms Nina | Neoperreo | confirmed | 3 | 3 | 7 |  |  | 857 | 793 | labelled | dembow; reggaeton; trap; cumbia; neoperreo | Y |  | Y | 1 | 1 | 1 | 1 | 1 | 0.800 | 0.900 | 0.800 | 0.800 | 0.900 |
| NEO-024 | Paul Marmota | Neoperreo | candidate |  |  |  |  |  | 695 |  | labelled | reggaeton; club music; neoperreo |  | coarse |  | A | 0 | A | A | 0.800 | 0.900 | 0.700 | 0.700 | 0.700 | 1 |
| NEO-025 | Rosa Perreo | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | hip-hop; dembow; reggaeton; house; trap; neo-perreo |  | absent |  | A | A | 0 | A | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-026 | Rosa Pistola | Neoperreo | confirmed | 8 | 5 | 15 |  |  | 643 | 63 | labelled | Neoperreo |  | colliding |  | 0 | 1 | 0 | 0 | 1 | 0.600 | 0.800 | 0.700 | 0.800 | 0.600 |
| NEO-027 | Sasha Sathya | Neoperreo | confirmed | 0 | 0 | 6 |  |  | 153 | 77 | labelled | reggaeton; trap; dancehall; cumbia; neoperreo |  | coarse |  | A | 1 | A | 0 | 0.800 | 0 | 0.900 | 0 | 0.800 | 0.600 |
| NEO-028 | Sassyggirl | Neoperreo | confirmed | 0 | 0 | 2 |  |  | 186 | 91 | labelled | neoperreo; electronic |  | coarse |  | A | A | A | A | 1 | 0.900 | 1 | 0.900 | 1 | 0.900 |
| NEO-029 | Six Sex | Neoperreo | confirmed | 3 | 3 | 17 | 25 | 2 | 3053 | 1009 | labelled | trance; techno; alternative reggaeton; europop; neoperreo | Y |  |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.800 | 1 | 0.900 |
| NEO-030 | Somadamantina | Neoperreo | candidate |  |  |  |  |  | 51 |  | labelled | trap; Spanish trap |  | coarse |  | A | 0 | A | A | 0.500 | 0 | 0.600 | 0 | 0.500 | 0.400 |
| NEO-031 | Taichu | Neoperreo | confirmed | 16 | 13 | 23 |  |  | 3825 | 1760 | labelled | pop; neoperreo | Y |  | Y | 1 | 1 | 1 | A | 0.800 | 1 | 0.800 | 0.900 | 0.900 | 0.900 |
| NEO-032 | Talisto | Neoperreo | confirmed | 0 | 0 | 4 |  |  | 621 | 125 | labelled | synthpop; reggaeton; neoperreo |  | coarse |  | A | 0 | A | A | 0.400 | 0.600 | 0.400 | 0.400 | 0.300 | 0.700 |
| NEO-033 | TECH GRL | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | neoperreo |  | absent |  | A | A | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-034 | Tomasa del Real | Neoperreo | confirmed | 7 | 4 | 15 | 24 | 4 | 3106 | 426 | labelled | reggaeton; neoperreo | Y |  | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.800 | 0.900 | 1 |
| NEO-035 | Ynfynyt Scroll | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | kuduro; dembow; reggaeton; pop; Afro house; Neo-perreo |  | absent |  | A | 1 | A | A | 0 | 0 | 0 | 0 | 0 | 0 |
| NEO-036 | Yung Beef | Neoperreo | candidate |  |  |  |  |  |  |  | labelled | Hip hop; reggaeton; trap; Spanish trap |  | absent |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |


## K. Protocol amendments and post-hoc log (verbatim)

### K.1 Amendment log (protocol.md)

| Date | Section | Change | Reason |
|---|---|---|---|
| 22 Nov 2026 (A1) | §5 | Operational failure classes: **colliding** = a non-broad inventory label that is *readable* (mapped to a Wikidata QID, or language in the Muzeeglot set or Latin-script MB tag) is not in the artist's gold-B, while gold-B has a non-broad label; **untranslated** = non-broad labels exist but none is readable; then coarse, absent. A labelled artist whose readable non-broad labels miss gold-B while gold-B itself has only broad labels counts as colliding. | With "colliding" first, any non-broad label that misses gold-B would always be colliding, so "untranslated" could never fire. Made before gold-B or E2 classification results existed. |
| 22 Nov 2026 (A2) | §7 | E4 matching: after stripping parentheses, a relevant (non-broad) gold-B label also matches when it occurs as whole words inside the model's label (e.g. "Durban gqom scene" ⊃ "gqom"). | Dev set (20 non-test artists): models routinely add a city or "scene" to the name. Decided on dev outputs only, before any test call. |
| 22 Nov 2026 (A3) | §7 | `max_tokens` 3000 for all E4 models; `mistralai/mistral-large-4-0` runs with `reasoning.effort = low`, the lowest it accepts, since it cannot switch reasoning off. JSON parsing takes the last complete JSON object in the reply. | Dev set: Mistral spent all 800 tokens reasoning (19/20 empty answers); Claude sometimes wrote prose or a corrected second object. After the fix: 20/20/20/19 valid. E4 prompt frozen after this dev run. |
| 22 Nov 2026 (A4) | §3 | Gold-B panel `max_tokens` raised from 1200 to 4000, with 24 parallel calls. Responses cut off by the old limit before any answer (empty content, `finish_reason = length`: DeepSeek 55/159, Qwen 5/162 at that point) were re-requested; complete responses were kept. JSON parsing takes the last complete object. | DeepSeek-V4-Pro reasons before answering and used the whole budget. Detected from response metadata during the run, before any adjudication or result was computed. |
| 22 Nov 2026 (A6) | §3 | Panel agreement Fleiss κ = 0.527 (items) is below the 0.6 threshold; the "revise guidelines and re-run" step was **not** carried out (author's decision, cost). The first-round gold-B is used as is; κ is reported as below threshold. Responses that still hit the 4000-token limit (8) are accepted as final (no answer = no labels). | Re-running the panel would cost ~$16. A stricter label normalisation was tested on the cached output and did not raise κ (0.521), so the disagreement is substantive (granularity, run-to-run noise), not spelling. |
| 23 Nov 2026 (A7) | §7 | E4 matching: instead of mapping every model label to a QID by Wikidata search, each relevant gold-B concept is expanded to its Wikidata labels and aliases in all languages; a model label matches if its normalised form equals one of these names, or (A2) contains one of ≥4 characters as whole words. | Wikidata rate-limited the per-label search to ~5 labels/min (1,955 labels ≈ 6 h). Same question (does the model name the gold concept?), more spelling variants covered. Decided before any E4 accuracy was computed. |
| 22 Nov 2026 (A5) | §9 | E6 implementation details: logistic fits use a light ridge (C = 100) because some cases have all-0 or all-1 outcomes (separation); the mixed-model sensitivity is a linear probability model with a random case intercept (statsmodels MixedLM); E3 outcome = hit@5 against any gold-B label (primary) and relevant gold-B labels (secondary); sensitivities S3/S6 run on the E2 outcome and the audio E5 outcomes. | Implementation choices not fixed in §9, written before E6 ran. |


### K.2 posthoc.md

Every decision taken after seeing the corpus or a result. Each is reported as post-hoc in the write-up.

## From corpus building (stage 2, before the experiments)

- Representativeness rule: expand beyond stage-1 artists only with ≥3 keys, artist-level evidence, or an own Wikipedia article naming the scene (`Run_meta.representative_rule`).
- Period limits for added tracks per case (`Run_meta.period_for_added_tracks`).
- Arca accepted into gold-A for Neoperreo (Wikipedia + Hypebot) although it was the stage-1 example of label collision.
- Wegz / Rozzma: boundary decisions for Mahraganat vs Egyptian hip-hop (see ENRICHMENT_PROCESS).
- Ma3azef NTS show counted as DJ evidence, not press; its non-mahraganat acts (The Synaptik, Muqata'a, Liqid) not included.
- Gold-A web verification read LLM-written search summaries (ENRICHMENT_PROCESS §8.2).

## 22 Nov 2026 (experiments day)

1. **No human annotator anywhere** (author's decision): gold-B is built by an LLM panel and adjudicated by rule. The runbook's E4 "manual audit of a random 20%" of hallucinations cannot be done; only the automatic MusicBrainz contradiction check is run.
2. **MusicBrainz data exists only for `confirmed` artists.** Enrichment pulled MB records (and, through the MB url relation, Wikidata/Wikipedia/ListenBrainz) only for the 113 confirmed MBIDs. The 61 `candidate` gold-A artists all have an MB candidate (`has_mb_candidate`) whose record was not pulled. In E1 they count as "no MB record"; this pushes MB coverage down, most in Amapiano (30 candidates) and Mahraganat (9). Reported next to every MB-based coverage figure.
3. **Deezer genre names are Italian.** The Deezer API localises genre names by client IP and the cache was filled from Italy (e.g. "Musica Africana", "Classica", "Colonne sonore"). Each genre id has exactly one name in the cache. In the E2 inventory, Deezer labels carry language `it`, and the genre id is kept. All Deezer genres are treated as broad (protocol §4).
4. **Wikipedia categories not in the inventory:** the cache holds article extracts only, and the runbook allows categories "where cheap".
5. **Truncated evidence URLs:** stage-2 stored some evidence URLs cut at about 80 characters (e.g. `https://www`, the donttakefake and hypebot article URLs), so they 404. 112/134 evidence URLs fetched with HTTP 200 (`results/gold_b/evidence_fetch_log.csv`). Not repaired, because repairing would mean new searches after seeing the data.
6. **Wikipedia evidence keys without a URL** (124 keys) are made citable from the cached article extract, with the URL rebuilt as `https://<lang>.wikipedia.org/wiki/<Title>`.
7. **Panel "level" (scene vs genre) is unstable** in the smoke test (Cyfred: amapiano tagged "genre" by 2 models, "scene" by 1). Relevance therefore uses the frozen broad-label list (protocol §4), not the panel's level; the level is only reported.
8. **Muzeeglot covers fr, en, es, nl, cs, ja.** It has no Ukrainian, Arabic, Zulu, Bengali, Hindi, Urdu or Italian, so native-language labels for Kyiv and Mahraganat are OOV by construction. This was known before E3 ran.
9. **Embedder bug fixed:** `embed_tracks_for_eleonora.py` called `laion_clap.CLAP_module` (no such attribute); fixed to `CLAP_Module`. No effect on outputs, since the script could not run before.
10. **iTunes previews are ~29.93–29.98 s,** so the window rule gives exactly one window per track. Preview audio was stored temporarily on disk to run the embedder and is deleted after embedding (runbook I6/I7: no audio kept).
12. **Duplicate Deezer pages replaced (author's decision after the E1 check).** Rule in `code/artists.py`: when a gold-A artist's matched page has < 100 fans and an identically named page has ≥ 10× the fans, the larger page becomes `deezer_id` (fans covariate) and the old page is kept as `deezer_alt_id`. Deezer genres are taken from both pages' albums. Applied to 2 artists (`data/deezer_fixes.csv`): Young Stunna (AMA-067) 82 → 35,339 fans; Mohamed Ramadan (MAH-012) 35 → 516,649 fans. Features, E1 and the E2 inventory were rebuilt; gold-B, E4 and E5 do not use Deezer pages.
13. **E4 hallucination rule corrected after seeing the rates.** The frozen rule (protocol §7) also flagged `active_from` more than 2 years from the MB begin year. For a Person, MB "begin" is the **birth** date: the difference is a median of 22 years and 98% of person checks "failed", giving 30–74% contradiction rates driven by the definition. The year check now applies to Groups only (MB begin = formation; 22% off by > 2 years); the country check is unchanged. Country mismatches (13% of checkable answers) include real ambiguity between country of origin and base (e.g. Venezuelan-born artists MB lists as Spain-based).
14. **S4 Deezer matches by Arabic name are partly stub pages:** 7 of the 13 Deezer pages found have < 15 fans. Real gains: Hassan Shakosh (9,210 fans), Hamo Bika (1,358), Omar Kamal (1,330), Abyusif (97), 3enba (182). The MB records found (5) have no tags and no genres.
15. **Mistral Large 4: 103 of 1,122 E4 responses unparseable** (reasoning still consumed the 3,000-token budget, or no JSON). They count as abstentions, not as wrong answers.
11. **E1 was computed before `protocol.md` was frozen.** It is descriptive and protocol-independent. The a priori "sparse cases" definition (the four non-control cases) was not changed after seeing E1, although E1 shows Amapiano is sparse in MusicBrainz too.

## 30 Nov 2026 (Deezer delivery, reviewer checks)

16. **E3 correction (reproducibility bug).** `e3.py` merged each gold concept's Wikidata labels from all cached copies with "last one wins". E4's alias lookups (23 Nov) added newer copies, so the 22 Nov run used different label strings for a few concepts. Labels are now the union of all cached copies (order-independent). Corrected relevant hit@5: Kyiv 0 → 0.067 (1/15), Neoperreo 0 → 0.028 (1/36); Asian Underground unchanged (0.038). 5 artists changed at k = 1/5/10, all in the "relevant" variant. H2 verdict unchanged. The 22 Nov artist hits are kept as `results/E3/artist_hits_2026-11-22.csv`.
17. **Deezer embeddings are 30-s previews, not full tracks** (delivery README). The runbook's "deezer_full" source does not exist; the comparison is preview vs preview. MERT pipelines match (time-mean per layer, one pass). CLAP differs: ours is the LAION music checkpoint on **one random 10-s crop** of each preview (`laion_clap` `rand_trunc`, seed 0); Deezer's is `laion/clap-htsat-unfused` averaged over three 10-s windows.
18. **Mean-centred vectors and per-layer MERT results are exploratory**, not in the frozen protocol (protocol §8 fixes the mean of all 13 layers, uncentred).
19. **Deezer delivery is confidential** (README): kept in `D:\capstone_deezer_delivery\`, read through `DEEZER_EMB_DIR`, never copied into the repo.

