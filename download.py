
import wbgapi as wb

indicators = [
    "NY.GDP.MKTP.KD.ZG", "NY.GDP.PCAP.KD", "NV.IND.MANF.ZS",
    "NV.SRV.TOTL.ZS", "NV.AGR.TOTL.ZS", "TX.VAL.TECH.MF.ZS",
    "GB.XPD.RSDV.GD.ZS", "NE.GDI.TOTL.ZS", "MS.MIL.XPND.GD.ZS",
    "SE.XPD.TOTL.GD.ZS", "IT.NET.USER.ZS", "SP.DYN.LE00.IN",
]

df = wb.data.DataFrame(
    indicators,
    time=range(2000, 2026),
    columns="series",   # one column per indicator
    skipAggs=True,      # drops "World", "South Asia" etc.
)

df.to_csv("world_data.csv")
print(df.shape)
print(df.isna().mean().sort_values())