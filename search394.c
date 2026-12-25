#include <stdio.h>
#include <stdlib.h>
#define MAXV 400000
int spf[MAXV+1]; int deficit[MAXV+1]; int stamp[MAXV+1]; int curstamp=1; int badcount;
void upd(int p,int d){if(stamp[p]!=curstamp){stamp[p]=curstamp;deficit[p]=0;}int b=deficit[p]>0;deficit[p]+=d;badcount+=(deficit[p]>0)-b;}
void add_factorial(int m,int sign){for(int p=2;p<=m;p++)if(spf[p]==p){int e=0,x=m;while(x){x/=p;e+=x;}upd(p,sign*e);}}
void add_number(int m,int sign){while(m>1){int p=spf[m],e=0;while(m%p==0){m/=p;e++;}upd(p,sign*e);}}
int S_val(int n,int j,int smax){curstamp++;badcount=0;add_factorial(j,1);if(!badcount)return 0;for(int s=1;s<=smax;s++){add_number(j+s,1);add_number(n+s,-1);if(!badcount)return s;}return -1;}
int main(int argc,char**argv){
 for(int i=2;i<=MAXV;i++){if(!spf[i]){spf[i]=i;if((long long)i*i<=MAXV)for(long long j=1LL*i;j<=MAXV;j+=i)if(!spf[j])spf[j]=i;}} spf[1]=1;
 int lo=atoi(argv[1]),hi=atoi(argv[2]),smax=argc>3?atoi(argv[3]):200000;
 for(int n=lo;n<=hi;n++){
  int prev=-1,status=1,failj=-1; int vals[10000];
  for(int j=1;j<n-1;j++){int s=S_val(n,j,smax);vals[j]=s;if(s<0){status=0;failj=j;break;}if(s<=prev){status=-1;failj=j;break;}prev=s;}
  if(status==1){printf("%d PROPERTY S:",n);for(int j=1;j<n-1;j++)printf(" %d",vals[j]);printf("\n");}
  else if(status==-1)printf("%d fail j=%d Sprev=%d S=%d\n",n,failj,vals[failj-1],vals[failj]);
  else printf("%d unresolved j=%d prev=%d\n",n,failj,prev);
  fflush(stdout);
 }
 return 0;}
