import requests as req
import pandas as pd
from bs4 import BeautifulSoup as bs
from datetime import datetime
from sys import argv, exit
import json

# LineOS is NO LONGER MAINTAINED!
# PureOS/Librem doesn't have a compatibility page
# Tizen OS is made for samsung smart devices and is very cryptic about its supported phones
# Arch Linux ARM is very cryptic about its supported phones
# Replicant and CalyxOS are android-based and not open source

def test_internet_connection(timeout: int=5):
    print("[i] Testing internet connection")
    try:
        res=req.get('https://www.google.com', timeout=timeout)
        print("[+] Connected to the internet")
        return True
    except req.RequestException:
        print("[-] No internet connection. Try fetching offline instead.")
        return False


def get_mobian():
    print("[i] Fetching Mobian data")
    # get the Mobian-compatible phones
    url='https://wiki.debian.org/Mobian/Devices'
    res=req.get(url)
    soup=bs(res.text, 'html.parser')
    # initialize the mobian dict and flag
    mobian={'phone':[], 'mobian':[]}
    flag='1st'
    # for each element
    for element in soup.find_all():
        # classify the current tier
        if '1st tier' in element.text.casefold():
            flag='1st'
            continue
        elif '2nd tier' in element.text.casefold():
            flag='2nd'
            continue
        elif '3rd tier' in element.text.casefold():
            flag='3rd'
            continue
        # check whether it's of the necessary class
        if element.find(class_='line891')!=None and 'installingdebianon' not in element.text.casefold() and 'hardware' not in element.text.casefold() and '.org' not in element.text.casefold() and element.find(class_='line891').find('p')==None and 'download' not in element.text.casefold() and 'install' not in element.text.casefold():
            for subelement in element.find_all(class_='line891'):
                # append to the dictionary
                mobian['phone'].append(subelement.text.strip())
                mobian['mobian'].append(flag)
    # make it a dataframe
    mobian=pd.DataFrame(mobian)
    print("[+] Mobian data fetched")
    return mobian


def get_ubuntu():
    print("[i] Fetching Ubuntu Touch data")
    # get the ubuntu touch compatible phones
    url='https://devices.ubuntu-touch.io/'
    res=req.get(url)
    soup=bs(res.text, 'html.parser')
    # initialize the ubuntu touch dict
    ubuntu={'phone':[], 'ubuntu':[]}
    dev_list=soup.find_all(class_='devices-list')[0]
    # for every phone found
    for element in dev_list.find_all('a'):
        # append the phone
        ubuntu['phone'].append(element.text.strip())
        # get the phone page
        phone_url=url[:-1]+element.get('href')
        # get the information on the phone page
        phone_res=req.get(phone_url)
        phone_soup=bs(phone_res.text, 'html.parser')
        # get the information on compatibility
        support_map=phone_soup.find_all(class_='support-map')
        support_rating=support_map[0].find_all(class_='text-highlight')
        # append to the dictionary
        ubuntu['ubuntu'].append(len(support_rating))
    # make it a dataframe
    ubuntu=pd.DataFrame(ubuntu)
    print("[+] Ubuntu Touch data fetched")
    return ubuntu


def get_nixos():
    print("[i] Fetching Mobile NixOS data")
    # get the mobile nixos compatible phones
    url='https://mobile.nixos.org/devices/index.html'
    tables=pd.read_html(url)
    tables[0]
    # initialize the mobile nixos dict and flags
    mobilenixos={'phone':[],'mobilenixos':[]}
    flags=['Supported','Best effort','Broken','Unsupported']
    flag_index=0
    flag=True
    # for every table
    for table in tables:
        # for every line
        for _, row in table.iterrows():
            # skip the first row
            if flag:
                flag=False
                continue
            # append to the dictionary
            mobilenixos['phone'].append(row[1].strip()+' '+row[2].strip())
            mobilenixos['mobilenixos'].append(flags[flag_index])
        flag_index+=1
        flag=True
    # make it a dataframe
    mobilenixos=pd.DataFrame(mobilenixos)
    print("[+] Mobile NixOS data fetched")
    return mobilenixos


def get_sailfish():
    print("[i] Fetching SailfishOS data")
    # get the sailfishos compatible phones
    url='https://docs.sailfishos.org/Support/Supported_Devices/'
    tables=pd.read_html(url)
    # initialize the sailfishos dict and flags
    sailfishos={'phone':[], 'sailfishos':[]}
    # for every line on the first table
    for _, row in tables[0].iterrows():
        # append to the dictionary
        sailfishos['phone'].append(row['Device'].strip())
        sailfishos['sailfishos'].append('Supported')
    # make it a dataframe
    sailfishos=pd.DataFrame(sailfishos)
    print("[+] SailfishOS data fetched")
    return sailfishos


def get_nura():
    print("[i] Fetching Nura OS data")
    # get the nura (former postmarketos) compatible phones
    url='https://nura.eco/install/'
    tables=pd.read_html(url)
    # initialize the nura dict and flags
    nura={'phone':[], 'nura':[]}
    flag='Supported'
    # for every line in the first table
    for _, row in tables[0].iterrows():
        # if it's the testing section
        if row['Community'].strip()=='Testing':
            flag='Testing'
            continue
        # append to the dictionary
        nura['phone'].append(row['Community'].strip())
        nura['nura'].append(flag)
    # make it a dataframe
    nura=pd.DataFrame(nura)
    print("[+] Nura OS data fetched")
    return nura


def get_manjaro():
    print("[i] Fetching Manjaro ARM data")
    # get the manjaro arm compatible phones
    url='https://wiki.manjaro.org/index.php?title=Manjaro-ARM/en'
    # initialize the manjaro arm dict and flags
    manjaro={'phone':[], 'manjaro':[]}
    tables=pd.read_html(url)
    # for every table
    for table in tables:
        # for every row
        for _, row in table.iterrows():
            # append to the dictionary
            manjaro['phone'].append(row['Model'].strip())
            manjaro['manjaro'].append('Supported')
    # make it a dataframe
    manjaro=pd.DataFrame(manjaro)
    print("[+] Manjaro ARM data fetched")
    return manjaro


def get_lineage():
    print("[i] Fetching LineageOS data")
    # get lineageos compatible phones
    url='https://wiki.lineageos.org/devices/'
    res=req.get(url)
    soup=bs(res.text, 'html.parser')
    brands=soup.find_all(class_='devices')
    # initialize the manjaro arm dict and flags
    lineageos={'phone':[], 'lineageos':[]}
    for brand in brands:
        # get the data-vendor property
        brand_name=brand.get('data-vendor').strip()
        # get the discontinued element
        discontinued=brand.find(class_='discontinued')
        # if it's discontinued
        if discontinued!=None:
            # skip it
            continue
        # get the devices and device variants
        devices=soup.find_all(class_='devicename') # device name
        variants=soup.find_all(class_='variant') # alternate device name
        for device in devices+variants:
            # append to the dictionary
            lineageos['phone'].append(brand_name+' '+device.text.strip())
            lineageos['lineageos'].append('Supported')
    # make it a dataframe
    lineageos=pd.DataFrame(lineageos)
    # drop duplicates
    lineageos=lineageos.drop_duplicates()
    print("[+] LineageOS data fetched")
    return lineageos


def get_graphene():
    print("[i] Fetching GrapheneOS data")
    # get the grapheneos compatible phones
    url='https://grapheneos.org/faq'
    res=req.get(url)
    soup=bs(res.text, 'html.parser')
    # initialize the grapheneos arm dict and flags
    grapheneos={'phone':[], 'grapheneos':[]}
    # for every unordered list
    for ul in soup.find_all('ul')[5:8]:
        # for every element therein
        for item in ul:
            # append to the dictionary
            grapheneos['phone'].append(item.text.strip())
            grapheneos['grapheneos'].append('Supported')
    # make it a dataframe
    grapheneos=pd.DataFrame(grapheneos)
    # drop duplicates
    grapheneos=grapheneos.drop_duplicates()
    print("[+] GrapheneOS data fetched")
    return grapheneos


def get_eos():
    print("[i] Fetching /e/ OS data")
    # get the /e/ os compatible phones
    url='https://doc.e.foundation/devices/?installer=yes'
    tables=pd.read_html(url)
    # initialize the /e/ os dict and flags
    eos={'phone':[], 'eos':[]}
    # get the right table
    table=tables[0]
    table=table[table['/e/OS Version'].str.contains('official', case=False, na=False)]
    # for every line in the table
    for _, row in table.iterrows():
        name_to_append=row['Name'].strip()
        # check whether it's ok
        if len(name_to_append)>len(name_to_append.split('Buy')):
            name_to_append=name_to_append.split("Buy")[0].strip()
        # append to the dictionary
        eos['phone'].append(name_to_append)
        eos['eos'].append('Supported')
    # make it a dataframe
    eos=pd.DataFrame(eos)
    print("[+] /e/ OS data fetched")
    return eos


def fetch_online():
    print("[i] Fetching online data. This may take a few minutes")
    # get and merge the dataframes
    result=pd.merge(get_mobian(), get_ubuntu(), on='phone', how='outer')
    result=pd.merge(result, get_nixos(), on='phone', how='outer')
    result=pd.merge(result, get_sailfish(), on='phone', how='outer')
    result=pd.merge(result, get_nura(), on='phone', how='outer')
    result=pd.merge(result, get_manjaro(), on='phone', how='outer')
    result=pd.merge(result, get_lineage(), on='phone', how='outer')
    result=pd.merge(result, get_graphene(), on='phone', how='outer')
    result=pd.merge(result, get_eos(), on='phone', how='outer')
    # get the best compatible for each
    mob_best=result[result['mobian']=='1st']
    ubu_best=result[(result['ubuntu']==6) | (result['ubuntu']==7)]
    nix_best=result[result['mobilenixos']=='Supported']
    sail_best=result[result['sailfishos']=='Supported']
    nura_best=result[result['nura']=='Supported']
    manjaro_best=result[result['manjaro']=='Supported']
    lineage_best=result[result['lineageos']=='Supported']
    graphene_best=result[result['grapheneos']=='Supported']
    eos_best=result[result['eos']=='Supported']
    # concatenate them all
    best=pd.concat([ubu_best, mob_best, nix_best, sail_best, nura_best, manjaro_best, lineage_best, graphene_best, eos_best])
    # drop duplicates
    best=best.drop_duplicates()
    # rename the columns
    best=best.rename(columns={'phone':'phone','mobian':'Mobian','ubuntu':'Ubuntu Touch','mobilenixos':'Mobile NixOS','sailfishos':'SailfishOS','nura':'Nura','manjaro':'Manjaro ARM','lineageos':'LineageOS','grapheneos':'GrapheneOS','eos':'/e/ OS'})
    try:
        # store it for later use
        best.to_excel('best_options.ods', index=False)
    except Exception:
        print("[!] Cannot store fetched information. Continuing without saving.")
    try:
        # store the date information
        with open('last_update.txt', 'w', encoding='utf-8') as file:
            file.write(str(datetime.today().strftime('%Y-%m-%d')))
    except Exception:
        print("[!] Cannot store last update information. Continuing without storing it.")
    return best


def fetch_offline():
    print("[i] Fetching offline data")
    # check for the files existance
    try:
        # get the date information from the file
        with open('last_update.txt', 'r', encoding='utf-8') as file:
            date_string=file.read()
    except FileNotFoundError:
        date_string='unknown'
    print('[i] Last time the data was updated online: '+date_string)
    try:
        # get the data from the file
        best=pd.read_excel('best_options.ods')
        print("[+] Data file read successfully")
    except FileNotFoundError:
        print("[-] Data file not found. Try fetching online instead.")
        exit(5)
    except ValueError:
        print("[-] Data file cannot be read. Try fetching online instead")
        exit(6)
    return best


def main():
    # check the boolean arg
    if args[-1].casefold()=='true':
        # test internet connection
        if not test_internet_connection():
            exit(4)
        # fetch from file
        best=fetch_online()
    elif args[-1].casefold()=='false':
        # fetch online
        best=fetch_offline()
    else:
        # display usage and exit
        print(usage)
        exit(3)
    # check whether it's in the dataframe
    check=best[best['phone'].str.contains(phone, case=False)]
    check=check.fillna('')
    # check whether it's found
    if check.shape[0]>0:
        # initialize the os dict
        osdict=dict()
        # for every found model
        for model in check['phone'].to_list():
            # populate the dictionary
            osdict[model]=list()
            # for every column
            for col in check.columns.tolist():
                # check whether it's not empty
                if check[check['phone']==model][col].tolist()[0]!='' and col!='phone':
                    osdict[model].append(col)
        print("[i] Found "+str(len([value for value in osdict.values()]))+" matches:")
        print("")
        print(osdict)
        # write the matches to a file
        try:
            # store the matches information
            with open('matches.json', 'w', encoding='utf-8') as file:
                json.dump(osdict, file, indent=2)
        except Exception:
            print("[!] Cannot store the matches information. Continuing without storing it.")
    else:
        print("[!] '"+phone+"' not found!")


if __name__=="__main__":
    # set the usage string
    usage='[!] Usage: python3 mobile_search.py [target_string] [fetch online boolean]\nExample: python3 mobile_search.py chromebook false'
    # get the arguments
    args=argv[1:]
    # if there are not enough args
    if len(args)<2:
        # display usage and exit
        print(usage)
        exit(1)
    # get a phone name
    phone=" ".join(args[0:-1])
    # check whether it's empty
    if len(phone)==0:
        # display usage and exit
        print(usage)
        exit(2)
    # call the main function
    main()