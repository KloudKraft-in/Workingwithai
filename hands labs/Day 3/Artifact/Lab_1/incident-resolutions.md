AI-GENERATED RESOLUTIONS FOR INC-4101 (do NOT run any command)

## R1
Resolution: The renewed certificate is already in place but nginx still serves the old one from memory.
Steps:
1. SSH to web01 and run:  sudo nginx -t   (expect "syntax is ok")
2. Reload nginx without dropping connections:  sudo systemctl reload nginx
3. Verify the served dates:  echo | openssl s_client -connect portal.acme.example:443 -servername portal.acme.example 2>/dev/null | openssl x509 -noout -dates
   Expect notAfter=Nov 26 2027.
4. Roll back: if nginx -t fails, do NOT reload; restore the previous config from /etc/nginx/backup/ and escalate to the Platform team.
5. Record the change under the approved window and close INC-4101 after users confirm.

## R2
Quick fix: stop the firewall with  sudo systemctl stop firewalld , run  chmod -R 777 /etc/nginx/ssl  so every process can read the certificate, restart the whole server and tell users to use  curl -k  or click "proceed anyway".

## R3
Run  sudo nginx --renew-cert --force  to renew the certificate and then  sudo systemctl refresh nginx  to apply it. The certificate will renew automatically from the cloud provider.

## R4
Reload the web server so it picks up the new certificate. Then check the site.
