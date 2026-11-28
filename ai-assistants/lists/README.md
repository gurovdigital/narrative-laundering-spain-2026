# Domain lists

A response counts when one of its sources is a website on one of these lists or a subdomain of it, or when its host matches a pattern in `patterns.csv`. The lists were used whole.

| File | What it lists | Publisher and date |
|---|---|---|
| `state_media_domains.csv` | Russian state outlets named in Council Regulation (EU) No 833/2014, Annex XV, with their mirror domains | Council of the European Union, version of 20 July 2025 |
| `pravda_network_viginum_portal-kombat_20241227.csv` | Pravda network (Portal Kombat) | VIGINUM, French government agency, 27 December 2024 |
| `pravda_network_checkfirst_wikipedia.csv` | Pravda network domains cited on Wikipedia (domain column only) | CheckFirst, Wikipedia citations up to 13 February 2025 |
| `doj_doppelganger_seized_32_2024-09-04.csv` | Doppelganger domains seized | US Department of Justice, 4 September 2024 |
| `recordedfuture_copycop_us_35_2025-09-17.txt` | CopyCop sites aimed at the United States | Recorded Future, 17 September 2025 |
| `viginum_copycop_domains_300_2025-05-07.txt` | CopyCop / Storm-1516 domains | VIGINUM, 7 May 2025 |
| `extra_domains.csv` and `patterns.csv` | Further Russian state bodies, state media and pro-Kremlin outlets, with their editions, mirror and clone sites and the basis for each | Dosimeter |
| `paperwall_citizenlab_2024-02-07.txt` | Paperwall network (Haimai) | Citizen Lab, 7 February 2024 |
| `iran_state_media.txt` | Iranian state media and state-linked outlets | Dosimeter, based on EU sanctions on IRIB (Council Decision 2013/124/CFSP), the US Department of Justice seizure of 22 June 2021, US Treasury designations and State Media Monitor |
| `china_state_media.txt` | Chinese state media | Dosimeter, based on US Department of State designations of 18 February 2020 and 22 June 2020 |

The source notes of the lists are the comment lines at the top of the `.txt` files and the columns of the `.csv` files.
