"""Rebuild historical charts and PDF from public records."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
R=Path(__file__).resolve().parents[1]
D=R/'docs'
data=R/'data'
risk=data/'risk'
v='modeled_net_trading_pnl_usd'
m=pd.read_csv(data/'core/monthly.csv').iloc[:59]
assert m.auction_month.iloc[-1]=='2026-11' and round(m[v].sum())==7002265
navy,teal,rust,pale='#132E45','#00796D','#B8412E','#DEE8E9'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.left':False,'axes.spines.right':False,'axes.spines.bottom':False,'text.color':navy,'xtick.color':navy,'ytick.color':navy})
def style(ax):
 ax.grid(axis='y',color=pale);ax.set_axisbelow(True);ax.tick_params(length=0,pad=7)
fig,(ax,b)=plt.subplots(2,1,figsize=(10,4.1),height_ratios=(2,1),sharex=True)
s=m[v].cumsum()/1e6
ax.plot(s,color=teal,lw=2.5)
ax.fill_between(s.index,0,s,alpha=.09,color=teal)
ax.text(58,s.iloc[-1]+.4,'$7.00M',ha='right',weight='bold')
ax.set_ylim(0,8.7);ax.set_yticks([0,2,4,6,8]);ax.set_ylabel('Net P&L ($M)')
b.bar(m.index,m.drawdown_from_prior_peak_usd/1000,color=rust,width=.78)
b.set_ylabel('Drawdown ($K)')
b.set_xticks([0,12,24,36,48,58],['Jan 2022','Jan 2023','Jan 2024','Jan 2025','Jan 2026','Nov 2026'])
for x in [ax,b]:style(x);x.set_xlim(-1,59)
fig.subplots_adjust(left=.11,right=.95,top=.97,bottom=.11,hspace=.12)
chart=D/'assets/pjm-ftr-performance.png'
fig.savefig(chart,dpi=180);plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(10,2.7),width_ratios=(2,1))
for ax,file,title,xt,ticks in zip(axs,['daily','monthly'],['December 2022  /  Delivery days','2025–26  /  Auctions'],[[0,7,14,21,24,30],range(6)],[['1','8','15','22','25','31'],['Sep','Oct','Nov','Dec','Jan','Feb']]):
 a=pd.read_csv(risk/('stress_'+file+'.csv'))
 y=a[v]/1000
 ax.bar(a.index,y,color=[teal if t>0 else rust for t in y])
 ax.set_title(title,loc='left',fontsize=11,weight='bold',pad=10)
 ax.set_xticks(xt,ticks);style(ax);ax.axhline(0,color=navy,lw=.55)
 ax.set_ylabel('Net ($K)')
fig.subplots_adjust(left=.09,right=.99,top=.84,bottom=.16,wspace=.29)
fig.savefig(risk/'stress.png',dpi=180);plt.close(fig)
c=canvas.Canvas(str(D/'currentiq-pjm-ftr-investor-brief.pdf'),pagesize=(612,792),invariant=1)
c.setTitle('CurrentIQ | PJM monthly FTRs | C3')
c.setAuthor('CurrentIQ')
def txt(x,y,t,sz=10,b=False,col=navy,right=False):
 font='Helvetica-Bold' if b else 'Helvetica'
 c.setFont(font,sz);c.setFillColor(HexColor(col))
 width=c.stringWidth(t,font,sz)
 assert (x-width if right else x)>=20 and (x if right else x+width)<=592,(t,width)
 (c.drawRightString if right else c.drawString)(x,y,t)
def line(y):
 c.setStrokeColor(HexColor(pale));c.line(40,y,572,y)
def start(p,title,subtitle):
 txt(40,751,'CurrentIQ     /     PJM MONTHLY FTRs',10,True,teal)
 txt(572,751,'14 DEC 2026     /     RESEARCH',9,True,navy,True);line(736)
 txt(40,698,title,25,True);txt(40,675,subtitle,11)
 line(50);txt(40,32,'HYPOTHETICAL PERFORMANCE     /     NO LIVE TRADES',8,True)
 txt(572,32,f'{p}   /   2',9,True,teal,True)
def para(y,lines):
 for i,t in enumerate(lines):txt(40,y-i*15,t,10)
start(1,'C3 ×4 earned $1.42M a year in replay','59 originating auctions, January 2022 through November 2026  /  One account, median fills')
for x,label,val in [(40,'TOTAL NET','$7.002M'),(176,'SHARPE','1.880'),(301,'AUCTION DRAWDOWN','-$105,943'),(459,'PEAK FUNDING','$4.114M')]:
 txt(x,636,label,8,True,teal);txt(x,612,val,18,True)
c.drawImage(str(chart),31,374,541,222)
txt(40,350,'Annual results by auction date',14,True)
def row(y,cells,b=False):
 for i,(x,t) in enumerate(zip([40,283,401,569],cells)):txt(x,y,t,10,b,teal if b else navy,i>0)
row(324,['Period','Net profit','Sharpe','Within-year drawdown'],True)
for i,(year,g) in enumerate(m.groupby(m.auction_month.str[:4])):
 y=300-24*i;line(y+15);a=g[v];peak=a.cumsum().cummax().clip(lower=0)
 row(y,[year if i!=4 else '2026 through Nov','$'+format(a.sum(),',.0f'),f'{a.mean()/a.std()*12**.5:.3f}','-$'+format(-(a.cumsum()-peak).min(),',.0f')])
txt(40,165,'The strongest year was also incomplete',13,True)
para(143,['The first eleven auctions of 2026 earned $2.08M. Through 2025 alone, annual net was $1.23M at',
'Sharpe 1.63. Setting the best auction to zero leaves $1.19M per year across all 59 months.',
'Model development used this history. The replay can overstate future performance.',
'Net deducts bid and holder fees. Financing, market impact and overhead are excluded.'])
c.showPage()
start(2,'Execution and loss exposure','Modeled awards depend on public purchase volumes and unchanged auction prices.')
txt(40,638,'How much of the portfolio would clear?',14,True)
para(616,['The account requested 10.55M MWh. The median case modeled 6.81M MWh of awards after shared',
'endpoint and directional limits. It retained 90% of incremental awards above the base benchmark.',
'The lower-quartile case earned $1.23M a year at Sharpe 1.93 and required $3.83M of peak funding.',
'About 58% of median net came from paths with no matching public buy. Requiring such a purchase',
'cuts modeled annual profit to $602,503. Actual market capacity remains unverified.'])
txt(40,517,'A delivery shock can exceed the auction drawdown',14,True)
c.drawImage(str(risk/'stress.png'),32,350,540,146)
para(328,['December 23–26, 2022 lost $248,992, including $130,596 on December 25. Gains on other days',
'offset part of that loss. October and November 2025 auctions together lost $28,898.',
'The largest delivery-month drawdown was $183,539. Modeled peak funding exceeds $2M.'])
line(264)
txt(40,234,'January 2027 is a separate C3 ×5 paper decision',14,True)
para(211,['C3 groups nodes by their response to shared transmission constraints. It scales the final MW on',
'one account. January uses five times base size for both delivery months. Later auctions return to',
'four times base size. The change came after the strategy cutoff. A new decision was timestamped',
'December 14 at 23:34:38 UTC, before the close. The earlier decision was withdrawn.',
'The fresh candidate build has no guarantee of exact historical parity. January has no settled P&L.'])
txt(40,90,'Review the data and signed evidence on GitHub',10,True,teal)
c.linkURL('https://github.com/jameskim247/pjm-ftr-paper-track-record',(40,86,305,104))
c.save()
with ZipFile(D/'source-snapshot.zip','w',ZIP_DEFLATED) as z:
 for p in sorted([R/'README.md',R/'STATUS.md',D/'pjm-ftr-investor-overview.md',*data.rglob('*.csv'),*data.rglob('*.md'),*(R/'proof').rglob('*.json'),*(R/'proof').rglob('*.tsr'),R/'proof/README.md',*(R/'scripts').glob('*.py')]):
    z.write(p,p.relative_to(R))
