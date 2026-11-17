```python
import os, json, time
from datetime import datetime, timezone
from dotenv import load_dotenv
import pandas as pd, requests, boto3

load_dotenv("../.env")
api_key = os.getenv("AEMET_API_KEY")
bucket_name = os.getenv("S3_BUCKET_NAME")
assert api_key and bucket_name
```


```python
df_miteco = pd.read_csv("../data/playas.csv", sep=",", encoding="utf-8", dtype={"Código_IN": str})
df_miteco["Código_IN"] = df_miteco["Código_IN"].str.zfill(5)

df_aemet = pd.read_csv("../data/playas_codigos.csv", sep=";", encoding="latin1",
                       dtype={"ID_PLAYA": str, "ID_MUNICIPIO": str})
df_aemet["ID_PLAYA"] = df_aemet["ID_PLAYA"].str.zfill(7)
df_aemet["ID_MUNICIPIO"] = df_aemet["ID_MUNICIPIO"].str.zfill(5)

print(df_miteco.shape, df_aemet.shape)
print(df_miteco["Provincia"].unique())
df_aemet.head()
```

    (3554, 80) (591, 8)
    <StringArray>
    [                'Málaga',       'Alicante/Alacant',             'Pontevedra',
                     'Huelva',                'Almería', 'Santa Cruz de Tenerife',
                     'Girona',               'A Coruña',              'Barcelona',
                    'Bizkaia',                  'Cádiz',     'Castellón/Castelló',
                    'Granada',              'Cantabria',               'Asturias',
                  'Tarragona',                'Melilla',                  'Ceuta',
          'Valencia/València',                   'Lugo',          'Illes Balears',
                   'Gipuzkoa',                 'Murcia',             'Las Palmas']
    Length: 24, dtype: str
    




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>ID_PLAYA</th>
      <th>NOMBRE_PLAYA</th>
      <th>ID_PROVINCIA</th>
      <th>NOMBRE_PROVINCIA</th>
      <th>ID_MUNICIPIO</th>
      <th>NOMBRE_MUNICIPIO</th>
      <th>LATITUD</th>
      <th>LONGITUD</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0301101</td>
      <td>Raco de l'Albir</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03011</td>
      <td>l'Alfàs del Pi</td>
      <td>38º 34' 31"</td>
      <td>-00º 03' 52"</td>
    </tr>
    <tr>
      <th>1</th>
      <td>0301401</td>
      <td>Sant Joan / San Juan</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03014</td>
      <td>Alicante/Alacant</td>
      <td>38º 22' 48"</td>
      <td>-00º 24' 32"</td>
    </tr>
    <tr>
      <th>2</th>
      <td>0301408</td>
      <td>El Postiguet</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03014</td>
      <td>Alicante/Alacant</td>
      <td>38º 20' 46"</td>
      <td>-00º 28' 38"</td>
    </tr>
    <tr>
      <th>3</th>
      <td>0301410</td>
      <td>Saladar</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03014</td>
      <td>Alicante/Alacant</td>
      <td>38º 17' 02"</td>
      <td>-00º 31' 08"</td>
    </tr>
    <tr>
      <th>4</th>
      <td>0301808</td>
      <td>La Roda</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03018</td>
      <td>Altea</td>
      <td>38º 36' 29"</td>
      <td>-00º 02' 16"</td>
    </tr>
  </tbody>
</table>
</div>




```python
PROVINCIA = "Málaga"  
ines = df_miteco[df_miteco["Provincia"].str.strip() == PROVINCIA]["Código_IN"].unique()
df_sel = df_aemet[df_aemet["ID_MUNICIPIO"].isin(ines)].head(15)
ids_playa = df_sel["ID_PLAYA"].tolist()
print(len(ines), len(ids_playa), ids_playa)
```

    14 15 ['2902503', '2902514', '2904101', '2905106', '2905402', '2906707', '2906712', '2906801', '2906906', '2906912', '2906921', '2907002', '2907502', '2907509', '2908202']
    


```python
id_playa = ids_playa[0]
url = f"https://opendata.aemet.es/opendata/api/prediccion/especifica/playa/{id_playa}"
r1 = requests.get(url, headers={"api_key": api_key, "Accept": "application/json"}, timeout=10)
r1.raise_for_status()
ctrl = r1.json()
print(ctrl)
r2 = requests.get(ctrl["datos"], timeout=10)
r2.raise_for_status()
r2.encoding = "ISO-8859-15"
datos = r2.json()
print(json.dumps(datos, ensure_ascii=False, indent=2)[:800])
```

    {'descripcion': 'exito', 'estado': 200, 'datos': 'https://opendata.aemet.es/opendata/sh/39180cf8', 'metadatos': 'https://opendata.aemet.es/opendata/sh/8ca2e7e3'}
    [
      {
        "origen": {
          "productor": "Agencia Estatal de Meteorología - AEMET. Gobierno de España",
          "web": "http://www.aemet.es",
          "language": "es",
          "copyright": "© AEMET. Autorizado el uso de la información y su reproducción citando a AEMET como autora de la misma.",
          "notaLegal": "http://www.aemet.es/es/nota_legal"
        },
        "elaborado": "2026-11-17T08:51:20",
        "nombre": "Bil-Bil y Arroyo de la Miel",
        "localidad": 29025,
        "prediccion": {
          "dia": [
            {
              "estadoCielo": {
                "value": "",
                "f1": 120,
                "descripcion1": "muy nuboso",
                "f2": 110,
                "descripcion2": "nuboso"
              },
              "viento": {
                "value": "",
                "f1": 210,
                "descripcion1": "flojo
    


```python
s3 = boto3.client("s3")
region = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
if region == "us-east-1":
    s3.create_bucket(Bucket=bucket_name)
else:
    s3.create_bucket(Bucket=bucket_name, CreateBucketConfiguration={"LocationConstraint": region})

ahora = datetime.now(timezone.utc)
ts = ahora.strftime("%Y-%m-%dT%H:%M:%SZ")
part = f"year={ahora.year}/month={ahora.month:02d}/day={ahora.day:02d}"

# Caso A: desde disco
s3.upload_file("../data/playas.csv", bucket_name,
               "bronce/catalogos/miteco_playas/v1/playas.csv",
               ExtraArgs={"Metadata": {"source": "MITECO_OpenData", "ingestion_timestamp": ts}})

# Caso B: desde RAM
body = json.dumps(datos, ensure_ascii=False, indent=2).encode("utf-8")
s3.put_object(Bucket=bucket_name,
              Key=f"bronce/meteorologia/aemet_prediccion_playas/{part}/pred_playa_{id_playa}_{ahora.strftime('%H%M%S')}.json",
              Body=body, ContentType="application/json",
              Metadata={"source": "AEMET_API", "ingestion_timestamp": ts})
```




    {'ResponseMetadata': {'RequestId': 'VBGK11EJ7Y0GED9K',
      'HostId': 'ogVtTtOKRHneJOCx4OLX+33RE1GrXe/wDJua76rK3CQ2aMFIP2eY4GD842gfu565rGd7uWVizRm9bSuCtDVKsHTs2LbkoyjA',
      'HTTPStatusCode': 200,
      'HTTPHeaders': {'x-amz-id-2': 'ogVtTtOKRHneJOCx4OLX+33RE1GrXe/wDJua76rK3CQ2aMFIP2eY4GD842gfu565rGd7uWVizRm9bSuCtDVKsHTs2LbkoyjA',
       'x-amz-request-id': 'VBGK11EJ7Y0GED9K',
       'server': 'AmazonS3',
       'date': 'Tue, 17 Nov 2026 09:58:41 GMT',
       'x-amz-server-side-encryption': 'AES256',
       'etag': '"19101008123e72906ae0dd5f71dea1ec"',
       'x-amz-checksum-crc32': 'cnM7HQ==',
       'x-amz-checksum-type': 'FULL_OBJECT',
       'content-length': '0'},
      'RetryAttempts': 0},
     'ETag': '"19101008123e72906ae0dd5f71dea1ec"',
     'ChecksumCRC32': 'cnM7HQ==',
     'ChecksumType': 'FULL_OBJECT',
     'ServerSideEncryption': 'AES256'}




```python
for o in s3.list_objects_v2(Bucket=bucket_name).get("Contents", []):
    print(o["Key"], s3.head_object(Bucket=bucket_name, Key=o["Key"])["Metadata"])
```

    bronce/catalogos/miteco_playas/v1/playas.csv {'ingestion_timestamp': '2026-11-17T09:58:39Z', 'source': 'MITECO_OpenData'}
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=11/day=17/pred_playa_2902503_095839.json {'ingestion_timestamp': '2026-11-17T09:58:39Z', 'source': 'AEMET_API'}
    


```python

```
