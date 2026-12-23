
import requests
import argparse
import os

def main():
    
    parser = argparse.ArgumentParser(description="Look if a web is responding")

    parser.add_argument("-u", "--url", type=str, required=True, help="the url of the web")
    parser.add_argument("--headers", action="store_true", help="shows the web headers")
    parser.add_argument("-o", "--output", type=str, help="keep the info in an archive")

    args = parser.parse_args()

    headers = args.headers
    url = args.url
    output = args.output


    response = requests.get(url, timeout=5)
    try:

        if response.status_code != 404:
            print(f"{url}------ Status code:{response.status_code}")

            if headers:
                for header_name, header_contain in response.headers.items():
                    print(f"HEADERS: {header_name}: {header_contain}")
            
            
            if output:
                line = f"{url} - {response.status_code}\n"

                if headers:
                    for header_name, header_contain in response.headers.items():
                        line += f"HEADERS: {header_name}: {header_contain}\n"




                with open(output, "a") as file:
                    file.write(f"{line}\n")
        
    except:
        print(f"[!]an error has ocurred[!]| u couldnt connect to {url}")

main()
    




