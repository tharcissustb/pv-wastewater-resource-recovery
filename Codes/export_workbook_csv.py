"""Export tabular reviewer data, preserving the worksheet's row order and values."""
import csv
from pathlib import Path
import openpyxl
ROOT=Path(__file__).resolve().parents[1]
A=['02_Source_Index','03_Bibliography_Audit','04_Citation_Map','05_Search_Log','06_Codebook','07_Evidence_Register','08_Critical_Appraisal','09_Wastewater_Data','10_Fluoride_Recovery','11_Nitrogen_Treatment','12_Organic_Carbon','13_Water_Reclamation','14_Product_Qualification','15_LCA_TEA_Evidence','16_Model_Parameters','17_Equation_Register','18_Mass_Balances','24_Figure_Register','25_Figure_Data','26_Table_Traceability','27_Decision_Gates','33_Claim_Verification','34_Chen_Original_Data','38_Source_Assessment','39_Table_Row_Audit','40_Parameter_Evidence','41_Online_Retrieval','42_Consolidated_Status','43_Final_Citation_Map']
B=['Figure_Register','F1_Loads','F3_Concentration','F3_Water','F4_Inputs','F4_Energy','F4_Donor','F4_PriceGrid','F4_ValueGrid','Concepts','Reference_Crosswalk','Source_Anchors','F1_Original_Descriptors','Final_Citation_Map']
def export(out):
    for material,sheets,folder in [('A',A,'Evidence'),('B',B,'Figure_Data')]:
        wb=openpyxl.load_workbook(ROOT/'Outputs'/f'Material_{material}_Final.xlsx',read_only=True,data_only=True)
        target=out/folder;target.mkdir(parents=True,exist_ok=True)
        for name in sheets:
            rows=list(wb[name].values)
            width=max((len(r) for r in rows),default=0)
            with (target/f'{name}.csv').open('w',encoding='utf-8',newline='') as f:
                csv.writer(f).writerows([list(r)+[None]*(width-len(r)) for r in rows])
        wb.close()
if __name__=='__main__':
    export(ROOT/'Data'/'regenerated')
