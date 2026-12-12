using System.Diagnostics;
using System.Numerics;
using System.Text.Json;

class Program {
  record Face(uint Mask,uint OppA,uint OppB);
  record Orbit(uint CanonicalMask,int Legal,int MaxEdges,int MinD,int MaxD,int Maximizers,uint Witness);
  static readonly List<(int a,int b)> Edges=new();
  static readonly List<Face> Faces=new();
  static readonly uint[] Stars=new uint[16];
  static readonly uint[] Cuts=new uint[32768];
  static readonly List<int> NonTree=new();
  static Orbit Check(uint start) {
    int best=-1,minD=int.MaxValue,maxD=int.MinValue,legal=0,ties=0;uint witness=0;
    foreach(uint cut in Cuts) {
      uint mask=start^cut;bool ok=true;
      foreach(Face f in Faces) if((mask&f.Mask)==f.Mask){ok=false;break;}
      if(!ok)continue;
      legal++;int e=BitOperations.PopCount(mask);if(e<best)continue;
      int D=0;foreach(Face f in Faces){uint p=mask&f.Mask;if(p==0)D++;else if(p==f.OppA||p==f.OppB)D--;}
      if(e>best){best=e;minD=D;maxD=D;ties=1;witness=mask;}
      else {ties++;if(D<minD){minD=D;witness=mask;}maxD=Math.Max(maxD,D);}
    }
    return new(start,legal,best,minD,maxD,ties,witness);
  }
  static uint Decode(int syndrome) {uint mask=0;for(int i=0;i<NonTree.Count;i++)if((syndrome&(1<<i))!=0)mask|=1u<<NonTree[i];return mask;}
  static void Main(string[] args) {
    var process=Process.GetCurrentProcess();process.PriorityClass=ProcessPriorityClass.BelowNormal;
    if(OperatingSystem.IsWindows()){long pm=process.ProcessorAffinity.ToInt64();process.ProcessorAffinity=new IntPtr(pm&-pm);}
    for(int v=0;v<16;v++)for(int i=0;i<4;i++)if((v&(1<<i))==0)Edges.Add((v,v^(1<<i)));
    int EdgeIndex(int a,int b)=>Edges.FindIndex(e=>(e.a==a&&e.b==b)||(e.a==b&&e.b==a));
    for(int i=0;i<32;i++){Stars[Edges[i].a]|=1u<<i;Stars[Edges[i].b]|=1u<<i;}
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int v=0;v<16;v++)if((v&((1<<i)|(1<<j)))==0){
      int x=v^(1<<i),y=v^(1<<j),z=x^(1<<j);
      int[] e={EdgeIndex(v,x),EdgeIndex(x,z),EdgeIndex(z,y),EdgeIndex(y,v)};
      Faces.Add(new((1u<<e[0])|(1u<<e[1])|(1u<<e[2])|(1u<<e[3]),(1u<<e[0])|(1u<<e[2]),(1u<<e[1])|(1u<<e[3])));
    }
    var tree=new HashSet<int>();for(int v=1;v<16;v++)tree.Add(EdgeIndex(v,v^(v&-v)));
    for(int i=0;i<32;i++)if(!tree.Contains(i))NonTree.Add(i);
    if(NonTree.Count!=17)throw new Exception("bad cycle dimension");
    for(int s=1;s<Cuts.Length;s++){int bit=BitOperations.TrailingZeroCount((uint)s);Cuts[s]=Cuts[s^(1<<bit)]^Stars[bit+1];}
    int requested=args.Length>0?int.Parse(args[0]):2000;
    double seconds=args.Length>1?double.Parse(args[1],System.Globalization.CultureInfo.InvariantCulture):120;
    var rng=new Random(860412);var seen=new HashSet<int>();var rows=new List<Orbit>();var clock=Stopwatch.StartNew();
    int[] seeds={0,131071};int bestMin=int.MinValue;Orbit? counter=null;
    for(int run=0;run<requested&&clock.Elapsed.TotalSeconds<seconds;run++){
      int key=requested>=131072?run:(run<seeds.Length?seeds[run]:rng.Next(131072));
      if(!seen.Add(key)){run--;continue;}
      Orbit row=Check(Decode(key));rows.Add(row);bestMin=Math.Max(bestMin,row.MinD);
      if(row.Legal>0&&row.MinD>0){counter=row;Console.WriteLine($"COUNTEREXAMPLE {JsonSerializer.Serialize(row)}");break;}
      if((run+1)%1000==0)Console.WriteLine($"orbits={rows.Count} seconds={clock.Elapsed.TotalSeconds:F3} largestMinD={bestMin}");
    }
    var result=new {orbits=rows.Count,gauges_per_orbit=32768,all_cuts_per_tested_orbit=true,all_Q4_orbits_checked=rows.Count==131072,cycle_dimension=17,largest_minimum_D_among_maximizers=bestMin,counterexample=counter,seconds=clock.Elapsed.TotalSeconds,edge_order=Edges.Select(e=>new[]{e.a,e.b}),non_tree_edge_indices=NonTree,results=rows};
    File.WriteAllText(requested>=131072?"q4-all-orbits-results.json":"q4-search-results.json",JsonSerializer.Serialize(result,new JsonSerializerOptions{WriteIndented=true}));
    Console.WriteLine(JsonSerializer.Serialize(new{orbits=rows.Count,bestMin,counter,seconds=clock.Elapsed.TotalSeconds}));
  }
}
