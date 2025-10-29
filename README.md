# 👋🏻 Leonardo de Moura Fuseti

Estudante de Defesa Cibernetica no Polo Estacio Piumhi MG . Formação tecnica em Tecnico em Redes de Computadores no IFMG Bambui MG , intusiasta na programação gostando muito de Python e evoluindo dia a dia .

### Conecte-se comigo

[![Perfil DIO](https://img.shields.io/badge/-Meu%20Perfil%20na%20DIO-30A3DC?style=for-the-badge)](https://www.dio.me/users/mourafuseti)
[![E-mail](https://img.shields.io/badge/-Email-000?style=for-the-badge&logo=microsoft-outlook&logoColor=E94D5F)](mailto:mourafuseti@gmail.com)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-000?style=for-the-badge&logo=linkedin&logoColor=30A3DC)](https://www.linkedin.com/in/leonardo-moura-fuseti-4052b0359/)

### Habilidades

![HTML](https://img.shields.io/badge/HTML-000?style=for-the-badge&logo=html5&logoColor=30A3DC)
![CSS3](https://img.shields.io/badge/CSS3-000?style=for-the-badge&logo=css3&logoColor=E94D5F)
![JavaScript](https://img.shields.io/badge/JavaScript-000?style=for-the-badge&logo=javascript&logoColor=F0DB4F)
![Sass](https://img.shields.io/badge/SASS-000?style=for-the-badge&logo=sass&logoColor=CD6799)
![Bootstrap](https://img.shields.io/badge/bootstrap-000?style=for-the-badge&logo=bootstrap&logoColor=553C7B)
[![Git](https://img.shields.io/badge/Git-000?style=for-the-badge&logo=git&logoColor=E94D5F)](https://git-scm.com/doc)
[![GitHub](https://img.shields.io/badge/GitHub-000?style=for-the-badge&logo=github&logoColor=30A3DC)](https://docs.github.com/)

### GitHub Stats

![GitHub Stats](https://github-readme-stats.vercel.app/api?username=mourafuseti&theme=transparent&bg_color=000&border_color=30A3DC&show_icons=true&icon_color=30A3DC&title_color=E94D5F&text_color=FFF)

# **SCANFULL v5.0**  
**Ferramenta de Reconhecimento e Pentest OSINT**  
**Criado por Leonardo de Moura Fuseti**  
*Copyright 2025 – All Rights Reserved*

---

![SCANFULL Banner](https://via.placeholder.com/800x200/FF0000/FFFFFF?text=SCANFULL+v6.2+-+By+Leonardo+Fuseti)

> **Scanner completo para OSINT, mapeamento de rede e auditoria web**  
> Desenvolvido para **pentesters, pesquisadores de segurança e estudantes de cibersegurança**.

---

## **Funcionalidades**

| Nº | Ferramenta | Descrição |
|----|------------|---------|
| 1 | **Consultar IP** | Geolocalização completa (cidade, ISP, coordenadas) |
| 2 | **Meu IP Público** | Descobre seu IP externo (útil com VPN/Tor) |
| 3 | **Consulta em Massa** | Processa lista de IPs de um arquivo `.txt` |
| 4 | **Limpar Tela** | Limpa o terminal |
| 5 | **Ajuda** | Menu detalhado com explicações |
| 6 | **Traceroute** | Mostra a rota até o alvo |
| 7 | **Nmap /24** | Mapeia dispositivos na rede local |
| 8 | **Nmap Host Específico** | Scan otimizado com 3 modos: Rápido, Médio, Completo |
| 9 | **Nikto Web Scan** | Varre vulnerabilidades em sites (XSS, SQLi, misconfig) |
| 10 | **Whois** | Consulta registro de domínio ou IP |
| 0 | **Sair** | Encerra o programa |

---

## **Instalação (Kali Linux)**

```bash
# 1. Atualize o sistema
sudo apt update

# 2. Instale as dependências
sudo apt install nmap nikto traceroute whois python3-pip -y

# 3. Instale requests
pip3 install requests

# 4. Crie a pasta de saída
mkdir -p /home/kali/forcabruta
```

---

## **Como Usar**

```bash
# 1. Salve o código
nano scanfull.py

# 2. Cole o código completo (v6.2)
# 3. Salve: Ctrl+O → Enter → Ctrl+X

# 4. Dê permissão de execução
chmod +x scanfull.py

# 5. Execute
./scanfull.py
```

---

## **Exemplo de Uso**

```bash
scanfull > 9
[?] Site ou IP: 192.168.1.1
[*] Nikto em 2 porta(s): 80, 443
[*] Salvando em: /home/kali/forcabruta
[+] Relatórios salvos:
    TXT:  /home/kali/forcabruta/scanfull_nikto_192_168_1_1_20251029_220000.txt
    HTML: /home/kali/forcabruta/scanfull_nikto_192_168_1_1_20251029_220000.html
```

---

## **Saídas Geradas**

Todos os relatórios são salvos em:  
**`/home/kali/forcabruta/`**

| Tipo | Formato | Exemplo |
|------|--------|--------|
| Geolocalização | `.txt` | `scanfull_geo_8.8.8.8_20251029_120000.txt` |
| Traceroute | `.txt` | `scanfull_trace_google.com_*.txt` |
| Nmap | `.txt` + `.xml` | `scanfull_nmap_192.168.1.1_fast_*.txt` |
| Nikto | `.txt` + `.html` | `scanfull_nikto_site.com_*.txt` |
| Whois | `.txt` | `scanfull_whois_example.com_*.txt` |

---

## **Interface (Tela Inicial)**

```
███████╗ ██████╗ █████╗ ███╗   ██╗███████╗██╗   ██╗██╗     ██╗     
...                                                   v 6.2
       <===[[ Criado por Leonardo de Moura Fuseti ]]===>
   <---(( Copyright 2025 - All Rights Reserved ))-->
   RELATÓRIOS SALVOS EM: /home/kali/forcabruta 

╔════════════════════════════════════════════════════════╗
║                GATEWAY DA REDE: 192.168.1.1            ║
╚════════════════════════════════════════════════════════╝

╔════════════════════════════════════════════════════════╗
║           SCANFULL v6.2 - MENU PRINCIPAL               ║
╚════════════════════════════════════════════════════════╝
  1. Consultar IP
  2. Meu IP Público
  ...
  0. Sair
```

---

## **Aviso Legal**

> **Use apenas em ambientes e alvos que você tem permissão explícita para testar.**  
> O autor **não se responsabiliza** por uso indevido.

---

## **Licença**

```
Copyright © 2025 Leonardo de Moura Fuseti
All Rights Reserved

Este software é de uso exclusivo para fins educacionais e de segurança autorizada.
Proibida a distribuição, modificação ou uso comercial sem permissão.
```

---

## **Contato**

- **Autor:** Leonardo de Moura Fuseti  
- **GitHub:** https://github.com/mourafuseti
- **YouTube:** [FUSETI DEFESA CIBERNETICA](https://www.youtube.com/@fuseti) 

---

**SCANFULL – Feito por quem entende de segurança.**  
**By Leonardo de Moura Fuseti © 2025**
