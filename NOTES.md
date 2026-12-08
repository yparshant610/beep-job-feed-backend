# What I changed

- The feed used the last number in a range, so it read `0-2 yrs` as two years and hid jobs freshers could apply for. It now uses the lowest number.
- City aliases missed inputs like `BANGALORE`. The lookup now trims spaces and ignores capitalization.
- The same job could show up twice if its details used different capitalization. The feed now compares the company, title, and normalized city without regard to case.
- I added `search()` and wired it up to `GET /jobs`. You can filter by city, title, and whether the role accepts freshers. Results come back newest first.
- I dropped the old case-sensitive comparisons and the last-number rule. The feed still uses the supplied JSON file.
- I kept the three starter tests and added 21 tests for search and the API.
