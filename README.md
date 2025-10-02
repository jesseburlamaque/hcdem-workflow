# hcdem-workflow

[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![WhiteboxTools](https://img.shields.io/badge/WhiteboxTools-2.4.0-grey?style=for-the-badge)](https://www.whiteboxgeo.com/)
[![Rasterio](https://img.shields.io/badge/Rasterio-1.3.9-yellow?style=for-the-badge)](https://rasterio.readthedocs.io/)
[![SAGA GIS](https://img.shields.io/badge/SAGA%20GIS-9.2.0-orange?style=for-the-badge)](http://www.saga-gis.org/)
[![Data Source](https://img.shields.io/badge/Data-ALOS%20AW3D30-red?style=for-the-badge)](https://www.eorc.jaxa.jp/ALOS/en/aw3d30/index.htm)

# Processamento de DEM para Análise Hidrológica na Bacia Amazônica
Este repositório contém uma série de scripts em Python para realizar o condicionamento hidrológico de Modelos Digitais de Elevação (DEMs), com foco em grandes bacias hidrográficas como a Amazônica. O objetivo principal é gerar um HCDEM (Hydrographically Conditioned DEM) a partir de dados brutos do ALOS AW3D30 e, em seguida, extrair redes de drenagem e sub-bacias.

---
## Objetivo?
Criar um fluxo de trabalho automatizado para transformar um DEM bruto em um Modelo Digital de Elevação Hidrologicamente Condicionado (MDEHC). Com esse modelo corrigido em mãos, o caminho ficaria livre para fazer análises hidrológicas mais precisas.

---

## Como?
A metodologia que adotei seguiu uma sequência de etapas para garantir que o fluxo de água no modelo fosse contínuo e realista. 

### A preparação
Antes de tudo, garanti que o DEM estivesse no mesmo sistema de referência dos outros dados, principalmente da rede hidrográfica que eu poderia usar para a etapa de "burn-in". Também verifiquei se existiam valores `NoData` nas bordas, porque isso costuma bagunçar os cálculos de fluxo.

### 1. Correção das depressões

Para que a água "soubesse" para onde escorrer, precisei eliminar as depressões falsas do modelo.

*   **"Breaching" primeiro**: Onde encontrei barreiras óbvias, como estradas ou aterros, a preferência foi usar uma técnica de "breaching". Em vez de preencher tudo, esse método "cava" um canal no obstáculo, o que me pareceu mais realista.
*   **Depois, o preenchimento**: Para as depressões que sobraram, apliquei o `Fill Sinks (Wang & Liu)`, que é um algoritmo bem conhecido e que funcionou bem para o que eu precisava.

### 2. Tratamento das áreas planas

Depois de preencher as depressões, algumas áreas ficaram perfeitamente planas. Para o fluxo não ficar "preso" ali, usei uma ferramenta (`Resolve Flats`) para criar um gradiente de declividade mínimo, só para dar um empurrãozinho na água.

### 3. "Queima" da rede de rios (Stream Burning)

Essa parte é opcional. Com um shapefile confiável da rede de drenagem, pode "queimar" esse traçado no DEM. Na prática, rebaixa um pouco a altitude do terreno ao longo dos rios para forçar o fluxo a seguir o caminho certo.

### 4. Cálculo da direção e do acúmulo de fluxo

Com o DEM finalmente condicionado é possível gerar alguns produtos.

*   **Direção do Fluxo**: Calculei o `Flow Direction` com o método D8.
*   **Acúmulo do Fluxo**: Em seguida, rodei o `Flow Accumulation`, que me deu um mapa mostrando onde a água se concentra mais.

### 5. Extração da drenagem e das bacias

Com o mapa de acúmulo pronto:

*   **Rede de Drenagem**: Apliquei um limiar (`threshold`) no mapa de acúmulo. Tive que testar alguns valores até que a densidade dos rios ficasse parecida com o que eu esperava para a região.
*   **Bacias Hidrográficas**: Por fim, gerei as bacias usando o mapa de direção de fluxo e a rede de drenagem que eu tinha acabado de extrair.

O resultado foi um conjunto de dados hidrologicamente consistentes, prontos para outras análises.
