// Floating-point exploration for the sixteen rows. Run with Node.js.
// The independent integer certificate uses the rows printed in the paper.
"use strict";

// Return the approximate cost and gradient. The variables are c0, h,
// then (a_j, u_j, v_j) for each translation. Use midpoints for J
// and a quadratic penalty at both normalized tail endpoints.
function objective(q, l, pen, slack) {
  return v => {
    const h = v[1], G = v.map(() => 0), V = v.slice();
    let cost = 0;
    for (let i = -q*1.5; i <= l; i++) {
      const low = i < 0;
      const p = low ? (-i-.5)/q : 1.5+2*Math.PI*i/(l*h);
      const t = low ? p : 1, r = low ? 1 : 1/p;
      const dr = low ? 0 : r*r*(p-1.5)/h;
      const x = p*h, dx = low ? p : 1.5;
      let D = v[0]*r, m = r*r-t*t, H = 1, U0 = -1, L = 0;
      for (let j = 2; j < v.length; j += 3) {
        const angle = x*(j+1)/6, s = Math.sin(angle), c = Math.cos(angle);
        const u = t*v[j+1]*s, F = u-r*v[j]*c, y = v[j+2];
        V[j] = s;
        V[j+1] = c;
        V[j+2] = F;
        D -= y*F*c;
        m += F*F;
        H -= y*y*s*s;
        L -= y*u*c;
        U0 += u*u;
      }
      const T = D*D+H*m, Y = 1-H;
      let gd = 0, gm = 0, gh = 0, gl = 0, gu = 0;
      if (low) {
        if (T > 0) {
          const R = Math.sqrt(Math.max(.001,H*(D*D-Y*m)));
          const b = T/(Math.max(.01,D)+R);
          cost += b/q;
          gd += (D-b)/R/q;
          gm += .5*H/R/q;
          gh += .5*(m-b*b)/R/q;
        }
        if (D < .02 || H < .05 || D*D-Y*m < .02) return [1e9,G];
      } else {
        const e = T+slack, f = L*L+H*U0+slack;
        if (e > 0) {
          cost += pen*e*e;
          gd += 4*pen*e*D;
          gh += 2*pen*e*m;
          gm += 2*pen*e*H;
        }
        if (f > 0) {
          cost += pen*f*f;
          gl += 4*pen*f*L;
          gh += 2*pen*f*U0;
          gu += 2*pen*f*H;
        }
        if (H < .005) {
          cost += pen*(H-.005)**2;
          gh += 2*pen*(H-.005);
        }
      }
      G[0] += gd*r;
      G[1] += (gd*v[0]+gm*2*r)*dr;
      for (let j = 2; j < v.length; j += 3) {
        const s = V[j], c = V[j+1], F = V[j+2], y = v[j+2];
        const u = t*v[j+1]*s, gf = -gd*y*c+2*gm*F, g0 = -gl*y*c+2*gu*u;
        G[j] -= r*c*gf;
        G[j+1] += t*s*(gf+g0);
        G[j+2] -= (gd*F+gl*u)*c+2*gh*y*s*s;
        G[1] += dx*(j+1)/6*((gf+g0)*t*v[j+1]*c+gf*r*v[j]*s
                +(gd*F+gl*u)*y*s-2*gh*y*y*s*c)-dr*gf*v[j]*c;
      }
    }
    return [cost,G];
  };
}

function bfgs(f, x, steps) {
  const n = x.length;
  const B = x.map((_,i) => x.map((__,j) => i === j ? .2 : 0));
  const dot = (a,b) => a.reduce((s,u,i) => s+u*b[i],0);
  const mv = (a,b) => a.map(v => dot(v,b));
  const add = (x,y,a=1) => x.map((u,i) => u+y[i]*a);
  let [s,g] = f(x);
  for (let l = 0; l < steps; l++) {
    const v = mv(B,g).map(t => -t), d = dot(g,v);
    if (!(d < -1e-18)) break;
    let a = 1, t, h, z;
    do {
      z = add(x,v,a);
      [t,h] = f(z);
      if (t <= s+.01*a*d) break;
      a /= 2;
    } while (a > 1e-13);
    if (a <= 1e-13) break;
    const u = add(z,x,-1), w = add(h,g,-1), b = mv(B,w);
    const div = dot(w,u), c = 1+dot(w,b)/div;
    if (div > 0) {
      for (let i = 0; i < n; i++) {
        for (let j = 0; j < n; j++) {
          B[i][j] += ((c*u[i]-b[i])*u[j]-u[i]*b[j])/div;
        }
      }
    }
    [x,s,g] = [z,t,h];
  }
  return x;
}

const n = 16;
let x = [.66,1.6/n];
for (let j = 1; j <= n; j++) {
  x.push(.16*Math.sqrt(j/n)/Math.sqrt(n),.72/Math.sqrt(j),.72/Math.sqrt(j));
}
for (const [q,l,pen] of [[80,360,1],[120,600,10],[240,1500,50]]) {
  x = bfgs(objective(q,l,pen,.00065),x,150);
}
// Simultaneously negating all three entries of a row has no effect.
const rows = x.map(z => Math.round(z*100000));
console.log(rows.slice(0,2));
for (let j = 2; j < rows.length; j += 3) {
  console.log(rows.slice(j,j+3).map(a => a*Math.sign(rows[j+1])));
}
