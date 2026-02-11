import requests
from tqdm import tqdm
import pandas as pd
import csv


excel_data_df = pd.read_excel('delphiautoparts_links_1.xlsx', sheet_name='Sheet1')
links_list = excel_data_df['x_'].tolist()
domain_list = excel_data_df['each_make'].tolist()
sr_list = excel_data_df['each_model'].tolist()

with open("delphiautoparts_data_1.csv", "a", newline='', encoding='utf-8')as savefile:
    writer = csv.writer(savefile)
    headings = ['search','domain_name','sr','applicationNote1','applicationNote2','applicationNote3','applicationNote4','applicationNote5','applicationNote6','applicationNote7','applicationNote8','applicationNote9','applicationNote10','aspiration','bedType','bedlength','block','bodynumdoors','bodytype','brakeabs','brakesystem','cc','cid','cylinder','cylinderheadtype','drivetype','engineMfr','enginedesignation','enginevalves','engineversion','enginevin','frontbraketype','frontspringtype','fueldeliverysubtype','fueldeliverytype','fuelsystemcontroltype','fuelsystemdesign','fueltype','ignitionsystemtype','liters','mfrbodycode','part','position','poweroutput','product','qty','rearbraketype','rearspringtype','region','steeringsystem','steeringtype','submodel','transmissionType','transmissioncontroltype','transmissioneleccontrolled','transmissionmfr','transmissionmfrcode','transmissionnumspeeds','vehicletype','wheelbase']
    writer.writerow(headings)
    cookies = {
        '_cfuvid': 'gFvH1jcb.zKnj08CsgaLLDKAYZQ2oDLrXxua.wU9zas-1770477684262-0.0.1.1-604800000',
        'sa-user-id': 's%253A0-b094ca1b-eba7-53c8-7021-16dbed92d775.I4N6eY94N6ZP7eW2lMMLxkyFWCr21g61I6NdYUEEWR8',
        'sa-user-id-v2': 's%253AsJTKG-unU8hwIRbb7ZLXdba8U1E.HsjhYx8dIo9NClctKklu7rcC9VWbRQNeDRlUUGQFzX0',
        'sa-user-id-v3': 's%253AAQAKIOEUKz4JEYs7aCCkoxeC9Q_otUEnfXWrWu6NC1uAKkbXEAEYAyC76pjKBjABOgRi0YmEQgRmy8mK.P7I2N0Eoy1NTZlG%252BybICnU87JXpDIfOrA%252FgpggzSsiw',
    }
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/json',
        'origin': 'https://www.delphiautoparts.com',
        'priority': 'u=1, i',
        'referer': 'https://www.delphiautoparts.com/parts-catalog?vehicleSearchSort-part=a&catalogTab=vehicle&vehicleSearchPerPage=10&vehicleSearchPage=1&year=1939&make=Mercury&model=Series+99A&product=&engine=',
        'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
        # 'cookie': '_cfuvid=gFvH1jcb.zKnj08CsgaLLDKAYZQ2oDLrXxua.wU9zas-1770477684262-0.0.1.1-604800000; sa-user-id=s%253A0-b094ca1b-eba7-53c8-7021-16dbed92d775.I4N6eY94N6ZP7eW2lMMLxkyFWCr21g61I6NdYUEEWR8; sa-user-id-v2=s%253AsJTKG-unU8hwIRbb7ZLXdba8U1E.HsjhYx8dIo9NClctKklu7rcC9VWbRQNeDRlUUGQFzX0; sa-user-id-v3=s%253AAQAKIOEUKz4JEYs7aCCkoxeC9Q_otUEnfXWrWu6NC1uAKkbXEAEYAyC76pjKBjABOgRi0YmEQgRmy8mK.P7I2N0Eoy1NTZlG%252BybICnU87JXpDIfOrA%252FgpggzSsiw',
    }
    for search, domain_name,sr in tqdm(zip(links_list, domain_list, sr_list)):
        json_data = {
            'Year': f'{search}',
            'Make': f'{domain_name}',
            'Model': f'{sr}',
            'Engine': {},
            'SortOrder': {
                'part': 'ASC',
            },
        }
        response = requests.post(
            'https://www.delphiautoparts.com/partscatalogapi/v1/nacatalog/getpartlist',
            cookies=cookies,
            headers=headers,
            json=json_data,
        ).json()
        for each_record in tqdm(response):
            applicationNote1=each_record.get('applicationNote1')
            applicationNote2=each_record.get('applicationNote2')
            applicationNote3=each_record.get('applicationNote3')
            applicationNote4=each_record.get('applicationNote4')
            applicationNote5=each_record.get('applicationNote5')
            applicationNote6=each_record.get('applicationNote6')
            applicationNote7=each_record.get('applicationNote7')
            applicationNote8=each_record.get('applicationNote8')
            applicationNote9=each_record.get('applicationNote9')
            applicationNote10=each_record.get('applicationNote10')
            aspiration=each_record.get('aspiration')
            bedType=each_record.get('bedType')
            bedlength=each_record.get('bedlength')
            block=each_record.get('block')
            bodynumdoors=each_record.get('bodynumdoors')
            bodytype=each_record.get('bodytype')
            brakeabs=each_record.get('brakeabs')
            brakesystem=each_record.get('brakesystem')
            cc=each_record.get('cc')
            cid=each_record.get('cid')
            cylinder=each_record.get('cylinder')
            cylinderheadtype=each_record.get('cylinderheadtype')
            drivetype=each_record.get('drivetype')
            engineMfr=each_record.get('engineMfr')
            enginedesignation=each_record.get('enginedesignation')
            enginevalves=each_record.get('enginevalves')
            engineversion=each_record.get('engineversion')
            enginevin=each_record.get('enginevin')
            frontbraketype=each_record.get('frontbraketype')
            frontspringtype=each_record.get('frontspringtype')
            fueldeliverysubtype=each_record.get('fueldeliverysubtype')
            fueldeliverytype=each_record.get('fueldeliverytype')
            fuelsystemcontroltype=each_record.get('fuelsystemcontroltype')
            fuelsystemdesign=each_record.get('fuelsystemdesign')
            fueltype=each_record.get('fueltype')
            ignitionsystemtype=each_record.get('ignitionsystemtype')
            liters=each_record.get('liters')
            mfrbodycode=each_record.get('mfrbodycode')
            part=each_record.get('part')
            position=each_record.get('position')
            poweroutput=each_record.get('poweroutput')
            product=each_record.get('product')
            qty=each_record.get('qty')
            rearbraketype=each_record.get('rearbraketype')
            rearspringtype=each_record.get('rearspringtype')
            region=each_record.get('region')
            steeringsystem=each_record.get('steeringsystem')
            steeringtype=each_record.get('steeringtype')
            submodel=each_record.get('submodel')
            transmissionType=each_record.get('transmissionType')
            transmissioncontroltype=each_record.get('transmissioncontroltype')
            transmissioneleccontrolled=each_record.get('transmissioneleccontrolled')
            transmissionmfr=each_record.get('transmissionmfr')
            transmissionmfrcode=each_record.get('transmissionmfrcode')
            transmissionnumspeeds=each_record.get('transmissionnumspeeds')
            vehicletype=each_record.get('vehicletype')
            wheelbase=each_record.get('wheelbase')
            data=[search,domain_name,sr,applicationNote1,applicationNote2,applicationNote3,applicationNote4,applicationNote5,applicationNote6,applicationNote7,applicationNote8,applicationNote9,applicationNote10,aspiration,bedType,bedlength,block,bodynumdoors,bodytype,brakeabs,brakesystem,cc,cid,cylinder,cylinderheadtype,drivetype,engineMfr,enginedesignation,enginevalves,engineversion,enginevin,frontbraketype,frontspringtype,fueldeliverysubtype,fueldeliverytype,fuelsystemcontroltype,fuelsystemdesign,fueltype,ignitionsystemtype,liters,mfrbodycode,part,position,poweroutput,product,qty,rearbraketype,rearspringtype,region,steeringsystem,steeringtype,submodel,transmissionType,transmissioncontroltype,transmissioneleccontrolled,transmissionmfr,transmissionmfrcode,transmissionnumspeeds,vehicletype,wheelbase]
            writer.writerow(data)
            print(data)
            savefile.flush()



csv_file = pd.read_csv('delphiautoparts_data_1.csv')
csv_file.to_excel('delphiautoparts_data_1.xlsx', index=False)

            