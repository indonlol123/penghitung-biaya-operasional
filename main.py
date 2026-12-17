"""CLI Python penghitung total biaya operasional bulanan dan rata-rata per hari kerja."""
import argparse
def biaya_operasional(daftar,hari_kerja=26):
    total=sum(daftar); return total,total/hari_kerja
def main():
    p=argparse.ArgumentParser(description="Biaya operasional"); p.add_argument("biaya",type=float,nargs="+"); p.add_argument("--hari",type=int,default=26); a=p.parse_args()
    t,h=biaya_operasional(a.biaya,a.hari); print(f"Total sebulan: Rp{t:,.0f}\nRata-rata per hari kerja: Rp{h:,.0f}")
if __name__=="__main__": main()
