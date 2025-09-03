#!/usr/bin/env python3


import argparse
import whois

parser = argparse.ArgumentParser(description="Recibimos información de un dominio.")
parser.add_argument("--host", '-H', help="Host objetivo para escaneo", required = True)
args = parser.parse_args()

def sacar_informacion():
              resultado = whois.whois(args.host)
              registrar = resultado.registrar
              creation = resultado.creation_date
              expiration = resultado.expiration_date
              name_servers = resultado.name_servers
              if all(item is None for item in [registrar, creation, expiration, name_servers]):
                print("❌ No se encontró información para este dominio.")
              else:
                print ('El registrador es: ', resultado)
                print ('La fecha de creación es: ', resultado)
                print ('La fecha de expiración es', resultado.expiration_date)
                print ('Servidores DNS: ', resultado.name_servers)
           
        
                    

   

sacar_informacion()

