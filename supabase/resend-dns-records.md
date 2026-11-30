# DNS records for sending email from mail.roundsocial.com (Resend)

Add these in the DNS zone for **roundsocial.com** (Hostinger: Domains → roundsocial.com → DNS / Nameservers).
They only touch the `mail` subdomain, so the existing Google Workspace email on roundsocial.com is not affected.

| Type  | Name (host)               | Value / points to | TTL |
|-------|---------------------------|-------------------|-----|
| TXT   | `resend._domainkey.mail`  | `p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDd3/5NCCUXtIMJdPqom0gMc1AsWvN4BDtPg+NqIuX+WErPTlzZ4wG7c8iOIUWzo/1qsLvL5C2dkTN4Lmn3Oct+0YnCDCfeQEDWu/vKJmCwd3YzBnqW6zsJ5gFnE8v0W3nvACHYVUfcDMxeupOwfGxf3XdXg6M9j7yCKQOPFo2wlQIDAQAB` | default |
| CNAME | `rsend.mail`              | `rsend-apne1.forge.rmta.net` | 3600 |
| CNAME | `send.mail`               | `send.forge.rmta.net` | 3600 |

After adding them, open Resend → Domains → mail.roundsocial.com → Verify.
