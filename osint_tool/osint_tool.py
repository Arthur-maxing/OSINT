import requests
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor

# Uma lista de sites para verificar a existência de um nome de usuário
# Nota: Alguns sites podem bloquear requisições automatizadas ou retornar falsos positivos.
SITES = {
    "GitHub": "https://github.com/{}",
    "Twitter": "https://twitter.com/{}",
    "Instagram": "https://www.instagram.com/{}/",
    "Reddit": "https://www.reddit.com/user/{}/",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
    "Keybase": "https://keybase.io/{}",
    "Steam": "https://steamcommunity.com/id/{}",
    "Twitch": "https://www.twitch.tv/{}",
    "Medium": "https://medium.com/@{}",
    "Vimeo": "https://vimeo.com/{}",
    "SoundCloud": "https://soundcloud.com/{}",
    "Patreon": "https://www.patreon.com/{}",
    "GitLab": "https://gitlab.com/{}",
    "Pinterest": "https://www.pinterest.com/{}/"
}

def check_site(site_name, url_template, username):
    url = url_template.format(username)
    # Usando um User-Agent comum para evitar bloqueios simples
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=5)
        # Uma resposta 200 geralmente indica que a página existe.
        # Obs: Algumas plataformas redirecionam ou sempre retornam 200, então esta é uma checagem básica.
        if response.status_code == 200:
            return site_name, url, True
        else:
            return site_name, url, False
    except requests.RequestException:
        return site_name, url, False

def main():
    parser = argparse.ArgumentParser(description="Uma ferramenta simples de OSINT para rastrear nomes de usuário em várias plataformas.")
    parser.add_argument("username", help="O nome de usuário (nickname) para pesquisar.")
    args = parser.parse_args()

    username = args.username
    print(f"[*] Iniciando busca pelo usuário: {username}")
    print("-" * 60)

    found_sites = []

    # Usando ThreadPoolExecutor para fazer requisições concorrentes e acelerar o processo
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = []
        for site_name, url_template in SITES.items():
            futures.append(executor.submit(check_site, site_name, url_template, username))
        
        for future in futures:
            site_name, url, is_found = future.result()
            if is_found:
                # Código de cor verde para encontrado (funciona na maioria dos terminais)
                print(f"[\033[92m+\033[0m] {site_name}: ENCONTRADO -> {url}")
                found_sites.append((site_name, url))
            else:
                # Código de cor vermelha para não encontrado
                print(f"[\033[91m-\033[0m] {site_name}: Não encontrado")

    print("-" * 60)
    print(f"[*] Busca concluída. O usuário foi encontrado em {len(found_sites)} plataformas.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[*] Busca interrompida pelo usuário.")
        sys.exit(0)
