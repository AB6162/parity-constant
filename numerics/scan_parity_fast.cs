// Fast scanner for the finite Goldbach parity inequality
//     S(n, D(n)) = sum_{d <= D(n), (d,n)=1} mu(d) log(d) / phi(d) < -1
// for all even n with 50000 < n <= NMAX.
//
// It uses the exact inclusion-exclusion formula
//     S(n,D) = sum_{e | rad(n)} mu(e) C_e(D),
//     C_e(D)  = sum_{d <= D, e | d} mu(d) log(d) / phi(d),
// with 64-bit integer arithmetic and double-precision logarithms.
//
// Build (Windows, .NET Framework):
//     csc.exe -optimize+ -out:scan_parity_fast.exe scan_parity_fast.cs
// Run:
//     scan_parity_fast.exe 100000000
//
// Verified output for NMAX = 3*10^8:
//     best = -1.103046716136 at n = 185074, D = 96.
using System;
using System.Diagnostics;

class ScanGoldbach
{
    static int isqrt(long x)
    {
        if (x <= 0) return 0;
        long r = (long)Math.Sqrt((double)x);
        while ((r + 1) * (r + 1) <= x) r++;
        while (r * r > x) r--;
        return (int)r;
    }

    static void Main(string[] args)
    {
        int NMAX = args.Length > 0 ? int.Parse(args[0]) : 100000000;
        int Dmax = isqrt(NMAX / isqrt(isqrt(NMAX))) + 5;
        Console.WriteLine("NMAX=" + NMAX + " Dmax=" + Dmax);

        // Sieve smallest prime factor
        int[] spf = new int[NMAX + 1];
        for (int p = 2; (long)p * p <= NMAX; p++)
        {
            if (spf[p] == 0)
            {
                spf[p] = p;
                for (long m = (long)p * p; m <= NMAX; m += p)
                {
                    if (spf[m] == 0) spf[m] = p;
                }
            }
        }
        for (int i = 2; i <= NMAX; i++) if (spf[i] == 0) spf[i] = i;

        // Mobius and phi up to Dmax
        int[] mu = new int[Dmax + 1];
        int[] phi = new int[Dmax + 1];
        bool[] isp = new bool[Dmax + 1];
        for (int i = 0; i <= Dmax; i++) { mu[i] = 1; phi[i] = i; isp[i] = true; }
        mu[0] = 0;
        if (Dmax >= 0) isp[0] = false;
        if (Dmax >= 1) isp[1] = false;
        for (int p = 2; p <= Dmax; p++)
        {
            if (isp[p])
            {
                for (int m = p; m <= Dmax; m += p)
                {
                    if (m != p) isp[m] = false;
                    mu[m] = -mu[m];
                }
                for (long m = (long)p * p; m <= Dmax; m += (long)p * p) mu[m] = 0;
                for (int m = p; m <= Dmax; m += p) phi[m] -= phi[m] / p;
            }
        }
        // term[d] = mu[d] log d / phi[d]
        double[] term = new double[Dmax + 1];
        for (int d = 1; d <= Dmax; d++)
        {
            if (mu[d] != 0) term[d] = mu[d] * Math.Log((double)d) / phi[d];
        }
        // C[e,D] = sum_{d<=D, e|d} term[d]
        double[,] C = new double[Dmax + 1, Dmax + 1];
        for (int e = 1; e <= Dmax; e++)
        {
            if (mu[e] == 0) continue;
            double s = 0.0;
            for (int d = e; d <= Dmax; d += e)
            {
                s += term[d];
                C[e, d] = s;
            }
            double last = 0.0;
            for (int D = 1; D <= Dmax; D++)
            {
                if (D % e == 0) last = C[e, D];
                else C[e, D] = last;
            }
        }

        int[] ps = new int[20];
        int[] divs = new int[512];
        int[] signs = new int[512];
        double best = -1e9;
        int bestN = 0, bestD = 0;
        long checkedN = 0;
        Stopwatch sw = Stopwatch.StartNew();

        for (int n = 50002; n <= NMAX; n += 2)
        {
            if ((n & 0xFFFFF) == 0)
            {
                Console.WriteLine("n=" + n + " best=" + best.ToString("F9") + " at " + bestN + " D=" + bestD + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
            }
            int D = isqrt((long)n / isqrt(isqrt(n)));
            if (D > Dmax) D = Dmax;
            // factor n, collect distinct odd primes
            int x = n;
            int k = 0;
            while (x > 1)
            {
                int p = spf[x];
                ps[k++] = p;
                while (x % p == 0) x /= p;
            }
            // inclusion-exclusion over distinct primes
            int nd = 1;
            divs[0] = 1; signs[0] = 1;
            for (int i = 0; i < k; i++)
            {
                int p = ps[i];
                int old = nd;
                for (int j = 0; j < old; j++)
                {
                    long e = (long)divs[j] * p;
                    if (e <= D)
                    {
                        divs[nd] = (int)e;
                        signs[nd] = -signs[j];
                        nd++;
                    }
                }
            }
            double S = 0.0;
            for (int j = 0; j < nd; j++) S += signs[j] * C[divs[j], D];
            checkedN++;
            if (S > best)
            {
                best = S; bestN = n; bestD = D;
                Console.WriteLine("new best " + best.ToString("F9") + " n=" + n + " D=" + D);
            }
        }
        Console.WriteLine("DONE checked=" + checkedN + " best=" + best.ToString("F12") + " n=" + bestN + " D=" + bestD + " elapsed=" + sw.Elapsed.TotalSeconds.ToString("F1"));
    }
}
