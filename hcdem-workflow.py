import whitebox
wbt = whitebox.WhiteboxTools()

base_dem = r"C:\Users\JesseBurlamaque\Documents\MDEHC\ALOS_DEM.tif"
dem_breached = r"C:\Users\JesseBurlamaque\Documents\MDEHC\V2\ALOS_DEM_breached.tif"
dem_filled = r"C:\Users\JesseBurlamaque\Documents\MDEHC\V2\ALOS_DEM_filled2.tif"
dem_pits_filled = r"C:\Users\JesseBurlamaque\Documents\MDEHC\V2\ALOS_DEM_pits_filled.tif"
edge_contam = r"C:\Users\JesseBurlamaque\Documents\MDEHC\V2\ALOS_DEM_edge_contamination.tif"

# 1. Breach Depressions (Least Cost)
wbt.breach_depressions_least_cost(
    dem=base_dem, 
    output=dem_breached, 
    dist=100, 
    max_cost=None, 
    min_dist=True, 
    flat_increment=None, 
    fill=True, 
    #callback=default_callback
)

# 2. Fill Depressions (Wang & Liu)
wbt.fill_depressions_wang_and_liu(
    dem=dem_breached, 
    output=dem_filled, 
    fix_flats=True, 
    flat_increment=None, 
    #callback=default_callback
)

# 3. Fill Single Cell Pits
wbt.fill_single_cell_pits(
    dem=dem_filled,
    output=dem_pits_filled
    #callback=default_callback
)

# 4. Verificação de contaminação das bordas

wbt.edge_contamination(
    dem=dem_pits_filled,
    output=edge_contam, 
    flow_type="mfd", 
    zfactor="8.99e-6", 
    #callback=default_callback
)


print("Processamento concluído. Seu MDEHC está em:", dem_pits_filled)
