none         n=60 pass=0.067 opened=0.00 timeout=0.28
oracle       n=60 pass=0.850 opened=0.98 timeout=0.03
key-only     n=60 pass=0.633 opened=0.88 timeout=0.08
key-wrong    n=60 pass=0.233 opened=0.88 timeout=0.13
key-generic  n=60 pass=0.317 opened=0.90 timeout=0.22
key-sibling  n=60 pass=0.150 opened=0.73 timeout=0.18
all
   key-only - key-wrong: +0.400 [+0.20, +0.60] p=0.0019 n=20
   key-only - key-generic: +0.317 [+0.08, +0.53] p=0.0202 n=20
   key-only - key-sibling: +0.483 [+0.28, +0.67] p=0.0005 n=20
   key-only - oracle: -0.217 [-0.37, -0.07] p=0.0221 n=20
   key-sibling - none: +0.083 [-0.02, +0.20] p=0.2541 n=20
   key-wrong - none: +0.167 [+0.02, +0.33] p=0.0971 n=20
   key-generic - none: +0.250 [+0.12, +0.40] p=0.0037 n=20
no weak generics
   key-only - key-wrong: +0.396 [+0.17, +0.62] p=0.0115 n=16
   key-only - key-generic: +0.458 [+0.23, +0.67] p=0.0041 n=16
   key-only - key-sibling: +0.542 [+0.29, +0.75] p=0.0022 n=16
   key-only - oracle: -0.208 [-0.38, -0.04] p=0.0623 n=16
   key-sibling - none: +0.083 [-0.02, +0.21] p=0.3756 n=16
   key-wrong - none: +0.229 [+0.06, +0.42] p=0.0648 n=16
   key-generic - none: +0.167 [+0.06, +0.29] p=0.0318 n=16
task none oracle key-only key-wrong key-generic key-sibling
earthquake-plate-calculation               0.00 1.00 1.00 0.00 0.00 0.00
llm-prefix-cache-replay                    0.00 1.00 1.00 1.00 0.00 0.00
crystallographic-wyckoff-position-analysis 0.00 0.67 1.00 0.00 0.33 0.00
dapt-intrusion-detection                   0.00 1.00 0.33 0.00 0.00 0.00
lab-unit-harmonization                     0.00 0.67 0.67 1.00 0.00 0.00
sec-financial-report                       0.00 1.00 1.00 0.00 0.00 0.00
threejs-structure-parser                   0.00 1.00 0.33 0.00 0.00 0.00
radar-vital-signs                          0.00 1.00 1.00 0.67 0.33 0.00
energy-market-pricing                      0.33 1.00 0.67 0.67 0.67 0.00
manufacturing-equipment-maintenance        0.00 0.67 1.00 0.00 0.00 0.00
mario-coin-counting                        0.00 1.00 0.33 0.00 0.00 0.00
latex-formula-extraction                   0.00 0.67 0.33 0.00 1.00 0.00
react-performance-debugging                0.00 1.00 0.33 0.00 0.33 0.33
syzkaller-ppdev-syzlang                    0.33 0.67 0.67 0.33 1.00 0.67
jpg-ocr-stat                               0.00 0.67 0.00 0.00 0.00 0.00
exoplanet-detection-period                 0.33 1.00 0.33 1.00 1.00 1.00
paper-anonymizer                           0.00 0.67 0.33 0.00 0.00 0.00
data-to-d3                                 0.00 0.67 0.67 0.00 0.00 0.00
gravitational-wave-detection               0.00 0.67 0.67 0.00 0.67 0.67
invoice-fraud-detection                    0.33 1.00 1.00 0.00 1.00 0.33
cost 9.442375
