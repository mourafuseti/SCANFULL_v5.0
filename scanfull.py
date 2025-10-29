#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# =============================================
#   SCANFULL
#   Aplicativo SCANFULL . Criado por Leonardo de Moura Fuseti
#   Copyright 2025 - All Rights Reserved
# =============================================
# SCANFULL v5.0 – Scanner Completo com Nmap + Nikto + Whois + Geolocalização


import argparse
import requests
import sys
import os
import time
import subprocess
import re
from datetime import datetime

# === PASTA DE SAÍDA ===
OUTPUT_DIR = "/home/kali/forcabruta"
os.makedirs(OUTPUT_DIR, exist_ok=True)  # Cria automaticamente

# === DEPENDÊNCIAS ===
try:
    import requests
except ImportError:
    print("\033[91m[!] Instale: pip3 install requests\033[0m")
    sys.exit(1)

# === CORES ===
class C:
    RED = '\033[31m'; YELLOW = '\033[93m'; LGREEN = '\033[92m'
    CYAN = '\033[96m'; BOLD = '\033[01m'; CLEAR = '\033[0m'
    PURPLE = '\033[95m'; BLUE = '\033[94m'; WHITE = '\033[97m'

# === FUNÇÃO: GATEWAY ===
def get_gateway():
    try:
        route = subprocess.check_output(['ip', 'route'], text=True)
        match = re.search(r'default via ([\d.]+)', route)
        return match.group(1) if match else None
    except:
        return None

# === FUNÇÕES GERAIS ===
def clear_screen():
    os.system('clear')

def print_banner():
    banner = f"""{C.RED}
███████╗ ██████╗ █████╗ ███╗   ██╗███████╗██╗   ██╗██╗     ██╗     
██╔════╝██╔════╝██╔══██╗████╗  ██║██╔════╝██║   ██║██║     ██║     
███████╗██║     ███████║██╔██╗ ██║█████╗  ██║   ██║██║     ██║     
╚════██║██║     ██╔══██║██║╚██╗██║██╔══╝  ██║   ██║██║     ██║     
███████║╚██████╗██║  ██║██║ ╚████║██║     ╚██████╔╝███████╗███████╗
╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝      ╚═════╝ ╚══════╝╚══════╝
                                                   v 5.0
{C.RED}"""
    print(banner)
    print(f"{C.LGREEN}{C.BOLD}       <===[[ Criado por Leonardo de Moura Fuseti ]]===> {C.CLEAR}")
    print(f"{C.YELLOW}{C.BOLD}       <---(( Copyright 2025 - All Rights Reserved ))--> {C.CLEAR}")
    print(f"{C.CYAN}{C.BOLD}          RELATÓRIOS SALVOS EM: {OUTPUT_DIR} {C.CLEAR}\n")

    gateway = get_gateway()
    status = f"GATEWAY DA REDE: {gateway}" if gateway else "GATEWAY: N/A"
    color = C.CYAN if gateway else C.YELLOW
    print(f"{color}{C.BOLD}╔{'═'*56}╗{C.CLEAR}")
    print(f"{color}{C.BOLD}║{status:^56}║{C.CLEAR}")
    print(f"{color}{C.BOLD}╚{'═'*56}╝{C.CLEAR}\n")

# --- GEOLOCALIZAÇÃO ---
def fetch_ip_info(ip: str = ""):
    url = f"http://ip-api.com/json/{ip}"
    headers = {'User-Agent': 'SCANFULL/6.2'}
    try:
        target = ip if ip else "seu IP público"
        print(f"{C.CYAN}[*] Consultando {target}...{C.CLEAR}")
        r = requests.get(url, headers=headers, timeout=10)
        data = r.json()
        if r.status_code != 200 or data.get('status') == 'fail':
            print(f"{C.RED}[!] {data.get('message', 'Erro')}{C.CLEAR}")
            return None
        return data
    except Exception as e:
        print(f"{C.RED}[!] Erro: {e}{C.CLEAR}")
        return None

def display_info(data):
    if not data: return
    a, b = f"{C.LGREEN}{C.BOLD}[+]", f"{C.CYAN}{C.BOLD}[*]"
    sep = f"{C.RED}<----------------->{C.CLEAR}"
    print(f"\n{C.PURPLE}{C.BOLD}═══[ GEOLOCALIZAÇÃO ]═══{C.CLEAR}\n")
    print(f"{a} IP: {data['query']}\n{sep}")
    print(f"{b} ISP: {data['isp']}\n{sep}")
    print(f"{a} Org: {data['org']}\n{sep}")
    print(f"{b} País: {data['country']} ({data['countryCode']})")
    print(f"{a} Cidade: {data['city']}\n{sep}")
    print(f"{b} Lat/Lon: {data['lat']}, {data['lon']}\n{sep}")
    print(f"{a} Fuso: {data['timezone']} | CEP: {data.get('zip', 'N/A')}")
    print(f"{C.YELLOW}")

def save_to_file(ip, data):
    if not data: return
    fn = os.path.join(OUTPUT_DIR, f"scanfull_geo_{ip}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(f"SCANFULL Geo Report - {datetime.now()}\n")
        f.write("="*50 + "\n")
        for k, v in data.items(): f.write(f"{k.title():15}: {v}\n")
    print(f"{C.LGREEN}[+] Geo salvo: {fn}{C.CLEAR}")

# --- TRACEROUTE ---
def run_traceroute(target):
    print(f"{C.CYAN}[*] Traceroute → {target}{C.CLEAR}")
    try:
        result = subprocess.run(['traceroute', target], capture_output=True, text=True, timeout=60)
        output = result.stdout if result.returncode == 0 else result.stderr
        print(f"{C.WHITE}{output}{C.CLEAR}")
        return output
    except Exception as e:
        print(f"{C.RED}[!] Traceroute falhou: {e}{C.CLEAR}")
        return None

# --- NMAP ---
def get_network():
    gateway = get_gateway()
    if not gateway: return None
    return '.'.join(gateway.split('.')[:-1]) + '.0/24'

# --- WHOIS ---
def run_whois(target):
    print(f"{C.CYAN}[*] Whois → {target}{C.CLEAR}")
    try:
        result = subprocess.run(['whois', target], capture_output=True, text=True, timeout=30)
        output = result.stdout
        if result.returncode != 0:
            print(f"{C.RED}[!] Whois falhou: {result.stderr}{C.CLEAR}")
            return None
        print(f"{C.WHITE}{output}{C.CLEAR}")
        return output
    except FileNotFoundError:
        print(f"{C.RED}[!] Instale: sudo apt install whois{C.CLEAR}")
        return None
    except Exception as e:
        print(f"{C.RED}[!] Erro: {e}{C.CLEAR}")
        return None

def save_whois(target, output):
    if not output: return
    fn = os.path.join(OUTPUT_DIR, f"scanfull_whois_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(f"SCANFULL Whois - {target}\n{datetime.now()}\n{'='*60}\n{output}")
    print(f"{C.LGREEN}[+] Whois salvo: {fn}{C.CLEAR}")

# --- NIKTO (SALVA EM /home/kali/forcabruta) ---
def nikto_scan(self):
    target = input(f"{C.CYAN}[?] Site ou IP: {C.CLEAR}").strip()
    if not target:
        return print(f"{C.RED}[!] Vazio!{C.CLEAR}")

    print(f"{C.CYAN}[*] Detectando portas web...{C.CLEAR}")
    ports = ['80', '443']
    try:
        result = subprocess.run(['nmap', '-p', '80,443,8080,8443', '--open', '-T4', target], 
                              capture_output=True, text=True, timeout=60)
        for line in result.stdout.splitlines():
            if "open" in line:
                port = line.split('/')[0]
                if port not in ports:
                    ports.append(port)
    except: pass

    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    safe_target = target.replace('.', '_').replace('/', '_')
    base = f"scanfull_nikto_{safe_target}_{ts}"
    txt_file = os.path.join(OUTPUT_DIR, f"{base}.txt")
    html_file = os.path.join(OUTPUT_DIR, f"{base}.html")

    print(f"{C.CYAN}[*] Nikto em {len(ports)} porta(s): {', '.join(ports)}{C.CLEAR}")
    print(f"{C.YELLOW}[*] Salvando em: {OUTPUT_DIR}{C.CLEAR}")

    full_output = f"SCANFULL Nikto Scan\nAlvo: {target}\nData: {datetime.now()}\nPortas: {', '.join(ports)}\n{'='*70}\n\n"

    for i, port in enumerate(ports):
        protocol = "https" if port in ['443', '8443'] else "http"
        url = f"{protocol}://{target}:{port}"
        print(f"{C.BLUE}[*] Nikto → {url}{C.CLEAR}")

        html_output = html_file if i == 0 else '/dev/null'
        cmd = ['nikto', '-h', url, '-output', html_output, '-Format', 'txt']
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            out = res.stdout or res.stderr
            full_output += f"\n=== {url} ===\n{out}\n"
            print(f"{C.LGREEN}[+] Concluído{C.CLEAR}")
        except subprocess.TimeoutExpired:
            msg = f"[!] Timeout em {url}\n"
            full_output += msg
            print(f"{C.RED}{msg.strip()}{C.CLEAR}")
        except Exception as e:
            msg = f"[!] Erro: {e}\n"
            full_output += msg
            print(f"{C.RED}{msg.strip()}{C.CLEAR}")

    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(full_output)

    print(f"{C.LGREEN}[+] Relatórios salvos:{C.CLEAR}")
    print(f"    TXT:  {txt_file}")
    if os.path.exists(html_file):
        print(f"    HTML: {html_file}")

# === MENU ===
class Menu:
    def __init__(self):
        self.options = {
            "1": ("Consultar IP Público", self.geo_ip),
            "2": ("Meu IP Público", self.my_ip),
            "3": ("Consulta em Massa", self.batch_geo),
            "4": ("Limpar Tela", clear_screen),
            "5": ("Ajuda", self.help),
            "6": ("Traceroute", self.traceroute),
            "7": ("Nmap Scan /24 (Rede Local)", self.nmap_network),
            "8": ("Nmap Host Específico", self.nmap_host),
            "9": ("Nikto Web Scan (Vulnerabilidades)", self.nikto_scan),
            "10": ("Whois (Domínio ou IP)", self.whois_scan),
            "0": ("Sair", sys.exit)
        }

    def display(self):
        print(f"{C.BLUE}{C.BOLD}╔{'═'*56}╗{C.CLEAR}")
        print(f"{C.BLUE}{C.BOLD}║{' SCANFULL v6.2 - MENU PRINCIPAL ':^56}║{C.CLEAR}")
        print(f"{C.BLUE}{C.BOLD}╚{'═'*56}╝{C.CLEAR}")
        for k, (desc, _) in self.options.items():
            color = C.RED if k == "0" else C.LGREEN
            print(f"  {color}{k}. {desc}{C.CLEAR}")
        print()

    def run(self):
        while True:
            self.display()
            choice = input(f"{C.YELLOW}scanfull > {C.CLEAR}").strip()
            if choice in self.options:
                try:
                    self.options[choice][1]()
                except KeyboardInterrupt:
                    print(f"\n{C.RED}[!] Cancelado.{C.CLEAR}")
                except Exception as e:
                    print(f"{C.RED}[!] Erro: {e}{C.CLEAR}")
            else:
                print(f"{C.RED}[!] Inválido!{C.CLEAR}")
            input(f"\n{C.CYAN}ENTER para continuar...{C.CLEAR}")
            clear_screen()
            print_banner()

    # === OPÇÕES DO MENU ===
    def geo_ip(self):
        ip = input(f"{C.CYAN}[?] IP: {C.CLEAR}").strip()
        if not ip: return
        data = fetch_ip_info(ip)
        if data:
            display_info(data)
            if input(f"{C.YELLOW}[?] Salvar? (s/N): {C.CLEAR}").lower() == 's':
                save_to_file(ip, data)

    def my_ip(self):
        data = fetch_ip_info()
        if data:
            display_info(data)
            if input(f"{C.YELLOW}[?] Salvar? (s/N): {C.CLEAR}").lower() == 's':
                save_to_file(data['query'], data)

    def batch_geo(self):
        path = input(f"{C.CYAN}[?] Arquivo IPs: {C.CLEAR}").strip()
        if not os.path.isfile(path): return print(f"{C.RED}[!] Arquivo não existe!{C.CLEAR}")
        with open(path) as f:
            ips = [l.strip() for l in f if l.strip()]
        results = []
        for i, ip in enumerate(ips, 1):
            print(f"{C.BLUE}[{i}/{len(ips)}] {ip} → ", end="")
            data = fetch_ip_info(ip)
            if data:
                results.append(data)
                print(f"{C.LGREEN}OK{C.CLEAR}")
            else:
                print(f"{C.RED}FALHOU{C.CLEAR}")
            time.sleep(1)
        if results and input(f"\n{C.YELLOW}[?] Exportar? (s/N): {C.CLEAR}").lower() == 's':
            out = os.path.join(OUTPUT_DIR, f"scanfull_batch_geo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
            with open(out, 'w', encoding='utf-8') as f:
                for d in results:
                    f.write(f"\n{'='*60}\nIP: {d['query']}\n{'-'*60}\n")
                    for k, v in d.items():
                        f.write(f"{k.title():15}: {v}\n")
            print(f"{C.LGREEN}[+] Batch salvo: {out}{C.CLEAR}")

    def traceroute(self):
        target = input(f"{C.CYAN}[?] Alvo: {C.CLEAR}").strip()
        if not target: return
        output = run_traceroute(target)
        if output and input(f"{C.YELLOW}[?] Salvar? (s/N): {C.CLEAR}").lower() == 's':
            fn = os.path.join(OUTPUT_DIR, f"scanfull_trace_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
            with open(fn, 'w') as f: f.write(output)
            print(f"{C.LGREEN}[+] Traceroute salvo: {fn}{C.CLEAR}")

    def nmap_network(self):
        network = get_network()
        if not network:
            print(f"{C.RED}[!] Rede não detectada!{C.CLEAR}")
            return
        print(f"{C.LGREEN}[+] Rede: {network}{C.CLEAR}")
        if input(f"{C.YELLOW}[?] Iniciar scan? (s/N): {C.CLEAR}").lower() != 's':
            return
        cmd = ['nmap', '-sn', '--open', '-T4', network]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
            print(f"{C.WHITE}{result.stdout}{C.CLEAR}")
            fn = os.path.join(OUTPUT_DIR, f"scanfull_nmap_net_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
            with open(fn, 'w') as f: f.write(result.stdout)
            print(f"{C.LGREEN}[+] Salvo: {fn}{C.CLEAR}")
        except: print(f"{C.RED}[!] Erro{C.CLEAR}")

    def nmap_host(self):
        target = input(f"{C.CYAN}[?] IP ou Host: {C.CLEAR}").strip()
        if not target: return print(f"{C.RED}[!] Vazio!{C.CLEAR}")

        print(f"\n{C.YELLOW}{C.BOLD}Modo de scan:{C.CLEAR}")
        print(f"  {C.LGREEN}1. Rápido (Top 100){C.CLEAR}")
        print(f"  {C.LGREEN}2. Médio (Top 1000){C.CLEAR}")
        print(f"  {C.LGREEN}3. Completo (Todas + versão){C.CLEAR}")
        choice = input(f"{C.YELLOW}scanfull:nmap > {C.CLEAR}").strip()

        cmd = ['nmap']
        suffix = target
        timeout = 90

        if choice == "1":
            cmd += ['-F', '--open', '-T5']
            suffix += "_fast"
            timeout = 60
        elif choice == "2":
            cmd += ['-p', '1-1000', '--open', '-T5']
            suffix += "_medium"
            timeout = 120
        elif choice == "3":
            cmd += ['-p-', '--open', '-sV', '-T4']
            suffix += "_full"
            timeout = 600
        else:
            cmd += ['-F', '--open', '-T5']
            suffix += "_fast"
            timeout = 60

        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        txt_file = os.path.join(OUTPUT_DIR, f"scanfull_nmap_{suffix}_{ts}.txt")
        xml_file = os.path.join(OUTPUT_DIR, f"scanfull_nmap_{suffix}_{ts}.xml")
        cmd += ['-oX', xml_file, target]

        try:
            print(f"{C.BLUE}[*] Executando: {' '.join(cmd)}{C.CLEAR}")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            output = result.stdout or result.stderr
            print(f"{C.WHITE}{output}{C.CLEAR}")
            with open(txt_file, 'w', encoding='utf-8') as f:
                f.write(f"SCANFULL Nmap - {target}\n{datetime.now()}\n{'='*70}\n{output}")
            print(f"{C.LGREEN}[+] Salvo em: {OUTPUT_DIR}{C.CLEAR}")
        except: print(f"{C.RED}[!] Erro{C.CLEAR}")

    def nikto_scan(self):
        nikto_scan(self)

    def whois_scan(self):
        target = input(f"{C.CYAN}[?] Domínio ou IP: {C.CLEAR}").strip()
        if not target: return print(f"{C.RED}[!] Vazio!{C.CLEAR}")
        output = run_whois(target)
        if output and input(f"{C.YELLOW}[?] Salvar? (s/N): {C.CLEAR}").lower() == 's':
            save_whois(target, output)

    def help(self):
        print(f"""
{C.PURPLE}{C.BOLD}╔{'═'*70}╗
║{' SCANFULL v6.2 - AJUDA DETALHADA ':^70}║
╚{'═'*70}╝{C.CLEAR}

  {C.LGREEN}1. Consultar IP{C.CLEAR} → Geolocalização
  {C.LGREEN}2. Meu IP Público{C.CLEAR}
  {C.LGREEN}3. Consulta em Massa{C.CLEAR}
  {C.LGREEN}4. Limpar Tela{C.CLEAR}
  {C.LGREEN}5. Ajuda{C.CLEAR}
  {C.LGREEN}6. Traceroute{C.CLEAR}
  {C.LGREEN}7. Nmap /24{C.CLEAR} → Rede local
  {C.LGREEN}8. Nmap Host{C.CLEAR} → Portas
  {C.LGREEN}9. Nikto Web Scan{C.CLEAR}
     → Salva em: {OUTPUT_DIR}
  {C.LGREEN}10. Whois{C.CLEAR} → Registro de domínio
  {C.RED}0. Sair{C.CLEAR}

{C.YELLOW}{C.BOLD}Criado por: Leonardo de Moura Fuseti{C.CLEAR}
{C.YELLOW}{C.BOLD}Copyright 2025 - All Rights Reserved{C.CLEAR}
        """)

# === MAIN ===
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--whois", help="Whois (CLI)")
    args = parser.parse_args()

    if args.whois:
        output = run_whois(args.whois)
        if output:
            save_whois(args.whois, output)
    else:
        clear_screen()
        print_banner()
        Menu().run()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{C.RED}[!] SCANFULL encerrado.{C.CLEAR}")