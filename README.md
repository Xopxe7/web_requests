# web_requests
check webs status code and endpoint

---
## pygobuster
For checking webs endpoints, is like a gobuster but better because I created it, you have to enter the url `--url`, the path `-w`, you can add a verbose `-v` and
you can keep all important data in an archive `-o` ex: 

```bash
python3 pygobuster.py --url https://github.com -w "/path/to/wordlist.txt"  -o endpoint.txt

cat endpoint.txt

[200] https://github.com/administrator
[200] https://github.com/adm
[200] https://github.com/panel
[200] https://github.com/control
[200] https://github.com/cpanel
[200] https://github.com/dashboard
[200] https://github.com/console
[200] https://github.com/manager
[200] https://github.com/management
[200] https://github.com/portal
```
---

## web_response 
For checking webs response, is and headers

```bash
python3 web_response.py --url http://github.com --headers -o response.txt

cat response.txt

-http://github.com- [200]
HEADERS: Date: Wed, 23 Dec 2026 20:44:22 GMT
HEADERS: Content-Type: text/html; charset=utf-8
HEADERS: Vary: X-PJAX, X-PJAX-Container, Turbo-Visit, Turbo-Frame, X-Requested-With, X-GitHub-Client-Version, Accept-Language, Accept, Sec-Fetch-Site,Accept-Encoding, Accept, X-Requested-With
HEADERS: content-language: en-US
HEADERS: ETag: W/"985403f5580ca79431c07ab481e972a3"
HEADERS: Cache-Control: max-age=0, private, must-revalidate
HEADERS: Strict-Transport-Security: max-age=31536000; includeSubdomains; preload
HEADERS: X-Frame-Options: deny
HEADERS: X-Content-Type-Options: nosniff
HEADERS: X-XSS-Protection: 0
HEADERS: Server: github.com
HEADERS: Content-Encoding: gzip
HEADERS: Accept-Ranges: bytes
HEADERS: Set-Cookie: _gh_sess=hPgK5jJKbd1TL3SonKQxTyuFEZi4Q944ohxhsENz6ZrYdOquR1S2hhKxkYz4e30oZqRDkeLQUVEvgCi4li6lZ1g%2BO22%2BmoxuGE6Jj611VCE8gwJi3Z6tsWeAN9ZvWjg%2BJ6tDOH%2FY17olMzDvnAdKcQuZ%2FyeZQaiK%2B4sOa7blMZKGc09P2TwegnB9CjreAbNE%2B9ZGj0LyMcN1iKgwerqhKoOUqTvHw1M%2B2GYK4cI24Sv7zBP9NC0fJ0pcoPRYhJKq1Ne%2BdptXu9gXJTLtB8MQ7Q%3D%3D--K%2FFbUTfS67ViqFiL--bRllbH%2BxNDkbEBqn9u10Og%3D%3D; path=/; HttpOnly; secure; SameSite=Lax, _octo=GH1.1.1325064522.1798058664; expires=Thu, 23 Dec 2027 20:44:24 GMT; domain=.github.com; path=/; secure; SameSite=Lax, logged_in=no; expires=Thu, 23 Dec 2027 20:44:24 GMT; domain=.github.com; path=/; HttpOnly; secure; SameSite=Lax
HEADERS: X-GitHub-Request-Id: 825C:100E04:14FBE:2CF81:6B2C32A7
HEADERS: x-github-edge-region: switzerlandnorth
HEADERS: Transfer-Encoding: chunked

etc...



```
