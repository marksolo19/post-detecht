import pandas as pd
import os
import json
from datetime import datetime

# Ruta del archivo Excel C:\Users\MarcoManfredi.AzureAD\
file_path = "C:\\Users\\MarcoManfredi.AzureAD\\Customs Watch\\CustomsWatch - Biblioteca de archivos de CW\\Competitors Detecht\\Kesimpta Competitors"
project = 'Kesimpta'
COLUMNS = [
    "Registro", "Innovador", "CONTINENT", "COUNTRY", "API", "BRAND NAME DRUG", 
    "HOLDER", "HOLDER COUNTRY", "LOCAL DISTRIBUTOR", "FF MANUFACTURER", 
    "FF MANUFACTURER COUNTRY", "API MANUFACTURER", "API MANUFACTURER COUNTRY", 
    "DOSAGE FORM", "STRENGTH", "UNIT", "STATUS", "FILING DATE", 
    "APPROVAL DATE", "APPROVED INDICATIONS"
]
# Define the strict column structure based on Results.json
template_columns = [
    "API", "REGION", "COUNTRY", "BRAND_NAME_DRUG", "HOLDER", "HOLDER_COUNTRY",
    "LOCAL_DISTRIBUTOR", "FF_MANUFACTURER", "FF_MANUFACTURER_COUNTRY",
    "API_MANUFACTURER", "API_MANUFACTURER_COUNTRY", "DOSAGE_FORM", "STRENGTH",
    "UNIT", "STATUS", "FILING_DATE", "APPROVAL_DATE", "APPROVED_INDICATIONS"
]

# Mapping columns from Excel to JSON
column_mapping = {
    'API': 'API',
    'CONTINENT': 'REGION',
    'COUNTRY': 'COUNTRY',
    'BRAND NAME DRUG': 'BRAND_NAME_DRUG',
    'HOLDER': 'HOLDER',
    'HOLDER COUNTRY': 'HOLDER_COUNTRY',
    'LOCAL DISTRIBUTOR': 'LOCAL_DISTRIBUTOR',
    'FF MANUFACTURER': 'FF_MANUFACTURER',
    'FF MANUFACTURER COUNTRY': 'FF_MANUFACTURER_COUNTRY',
    'API MANUFACTURER': 'API_MANUFACTURER',
    'API MANUFACTURER COUNTRY': 'API_MANUFACTURER_COUNTRY',
    'DOSAGE FORM': 'DOSAGE_FORM',
    'STRENGTH': 'STRENGTH',
    'UNIT': 'UNIT',
    'STATUS': 'STATUS',
    'FILING DATE': 'FILING_DATE',
    'APPROVAL DATE': 'APPROVAL_DATE',
    'APPROVED INDICATIONS': 'APPROVED_INDICATIONS'
}

# Get the current date and time
current_time = datetime.now().strftime('%Y%m%d_%H%M%S')

# Obtener el nombre del archivo desde un argumento de entrada
if len(project) > 1:
    # project = sys.argv[1] # Nombre del proyecto = Kesimpta
    file_name = f"Gx-Bx Regulatory Information {project} competitors.xlsx" 
else:
    raise ValueError("Por favor, proporciona el nombre del archivo como argumento de entrada.")

# Combinar la ruta y el nombre del archivo
excel_file = os.path.join(file_path, file_name)

# Cargar el archivo Excel
excel_data = pd.ExcelFile(excel_file)

# Lista para almacenar los DataFrames filtrados
filtered_dataframes = []

# Iterar sobre todas las hojas del archivo Excel
for sheet_name in excel_data.sheet_names:
    if 'Lineamientos' not in sheet_name or 'Superseeded' not in sheet_name:
        # Leer la hoja actual
        sheet_df = pd.read_excel(excel_file, sheet_name=sheet_name, header=1)  # header=1 para leer desde la fila 2
        
        # Verificar si la columna 'Holder' existe en la hoja
        if 'Innovador' in sheet_df.columns and 'Registro' in sheet_df.columns:
            # Filtrar las columnas que están en la lista COLUMNS
            sheet_df = sheet_df[[col for col in COLUMNS if col in sheet_df.columns]]
            # Apply strip to all string columns
            sheet_df = sheet_df.apply(lambda col: col.map(lambda x: x.strip() if isinstance(x, str) else x))
            #Filtrar por Registro = 1 // 0 quiere decir que es una país sin registros.
            # Filtrar las filas donde Holder == 0 //1 quiere decir que es un innovador
            filtered_df = sheet_df[(sheet_df['Innovador'] == 0) & (sheet_df['Registro'] == 1)]
            # Agregar el DataFrame filtrado a la lista
            if len(filtered_df) > 0:
                filtered_dataframes.append(filtered_df)
                print(f"Se encontraron {len(filtered_df)} filas en la hoja '{sheet_name}'.")   
            else:
                # Agregar una fila con el país y observaciones
                empty_row = {
                    'API': sheet_name.replace('Bx ', '').replace('Gx ', ''),
                    'CONTINENT': 'No Gx-Bx products identified for this product.',
                    'COUNTRY': 'N/A',
                    'BRAND_NAME_DRUG': 'N/A',
                    'HOLDER': 'N/A',
                    'HOLDER_COUNTRY': 'N/A',
                    'LOCAL_DISTRIBUTOR': 'N/A',
                    'FF_MANUFACTURER': 'N/A',
                    'FF_MANUFACTURER_COUNTRY': 'N/A',
                    'API_MANUFACTURER': 'N/A',
                    'API_MANUFACTURER_COUNTRY': 'N/A',
                    'DOSAGE_FORM': 'N/A',
                    'STRENGTH': 'N/A',
                    'UNIT': 'N/A',
                    'STATUS': 'N/A',
                    'FILING_DATE': 'N/A',
                    'APPROVAL_DATE': 'N/A',
                    'APPROVED_INDICATIONS': 'N/A'
                }
                filtered_dataframes.append(pd.DataFrame([empty_row]))
                print(f"No se encontraron filas en la hoja '{sheet_name}'. Se agregó una fila con observaciones.")
# Concatenar todos los DataFrames filtrados en uno solo
final_dataframe = pd.concat(filtered_dataframes, ignore_index=True)

# Create output DataFrame with strict columns
output_df = pd.DataFrame(columns=template_columns)

# Populate data based on mapping
for json_col in template_columns:
    if json_col in column_mapping.values():
        excel_col = [k for k, v in column_mapping.items() if v == json_col][0]
        output_df[json_col] = final_dataframe[excel_col].fillna('N/A')
    else:
        output_df[json_col] = 'N/A'

# Ensure datetime columns are converted to strings
output_df['FILING_DATE'] = pd.to_datetime(output_df['FILING_DATE'], errors='coerce').dt.strftime('%Y-%m-%d').fillna('N/A')
output_df['FILING_DATE'] = output_df['FILING_DATE'].replace('1900-01-01', 'N/A').replace('01/01/1900', 'N/A')

output_df['APPROVAL_DATE'] = pd.to_datetime(output_df['APPROVAL_DATE'], errors='coerce').dt.strftime('%Y-%m-%d').fillna('N/A')
output_df['APPROVAL_DATE'] = output_df['APPROVAL_DATE'].replace('1900-01-01', 'N/A').replace('01/01/1900', 'N/A')

# Convert the DataFrame to JSON format
output_json = output_df.to_dict(orient='records')

# Write to a new JSON file with the timestamp
with open(rf'{file_path}\archivos_json\Results.json', 'w') as file:
    json.dump(output_json, file, indent=2)

print('Kesimpta.json has been created successfully.')
print('buscar el json y pegarlo el storage.')