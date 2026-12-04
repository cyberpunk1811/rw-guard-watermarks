# Results for `runs/baseline_e9/best.pt`

Seen schemes: ['dct_qim', 'dwt_qim', 'ss_spatial', 'fft_ring'] - unseen: ['nmp_freq', 'svd_qim', 'dct_svd']

Fixed operating point: logit > 1.141 (1% FPR on validation)


## 1 in-distribution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| COCO 256px (seen schemes) | 3000 | 0.859 | 0.165 | 0.045 | 0.295 | 0.035 |

## 2 benign post-processing

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| none | 3000 | 0.877 | 0.194 | 0.051 | 0.350 | 0.041 |
| jpeg95 | 3000 | 0.863 | 0.120 | 0.041 | 0.317 | 0.033 |
| jpeg85 | 3000 | 0.853 | 0.171 | 0.049 | 0.199 | 0.015 |
| jpeg75 | 3000 | 0.846 | 0.141 | 0.026 | 0.155 | 0.013 |
| noise1 | 3000 | 0.871 | 0.206 | 0.051 | 0.342 | 0.039 |
| noise2 | 3000 | 0.862 | 0.194 | 0.053 | 0.353 | 0.045 |
| blur0.5 | 3000 | 0.868 | 0.151 | 0.063 | 0.177 | 0.015 |
| bright | 3000 | 0.830 | 0.164 | 0.047 | 0.249 | 0.027 |

## 3 resolution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| 128px | 3000 | 0.860 | 0.109 | 0.035 | 0.373 | 0.050 |
| 256px | 3000 | 0.859 | 0.165 | 0.045 | 0.295 | 0.035 |
| 384px | 3000 | 0.859 | 0.191 | 0.048 | 0.229 | 0.015 |

## 4 unseen scheme

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| unseen attacker ['nmp_freq', 'svd_qim', 'dct_svd'] | 3000 | 0.817 | 0.031 | 0.009 | 0.077 | 0.024 |
| unseen victim+attacker ['nmp_freq', 'svd_qim', 'dct_svd'] | 3000 | 0.580 | 0.001 | 0.000 | 0.003 | 0.024 |

## 5 cross-domain (PACS)

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| art_painting | 800 | 0.842 | 0.147 | 0.058 | 0.350 | 0.052 |
| cartoon | 800 | 0.891 | 0.297 | 0.003 | 0.028 | 0.003 |
| photo | 800 | 0.819 | 0.105 | 0.052 | 0.360 | 0.058 |
| sketch | 800 | 0.897 | 0.345 | 0.212 | 0.003 | 0.000 |

## 6 adversarial (fraction of re-watermarked images still flagged)

| attack | detected |
|---|---|
| clean positives detected | 0.400 |
| PGD-10 eps=0.5/255 | 0.000 |
| PGD-10 eps=1.0/255 | 0.000 |
| PGD-10 eps=2.0/255 | 0.000 |

## Per watermark-combination (in-distribution, fraction flagged as re-watermarked)

| combo | label | n | flagged |
|---|---|---|---|
| clean | 0 | 762 | 0.004 |
| dct_qim>dct_qim | 1 | 94 | 0.277 |
| dct_qim>dwt_qim | 1 | 110 | 0.518 |
| dct_qim>fft_ring | 1 | 105 | 0.219 |
| dct_qim>ss_spatial | 1 | 79 | 0.418 |
| dwt_qim>dct_qim | 1 | 80 | 0.438 |
| dwt_qim>dwt_qim | 1 | 110 | 0.236 |
| dwt_qim>fft_ring | 1 | 98 | 0.224 |
| dwt_qim>ss_spatial | 1 | 88 | 0.352 |
| fft_ring>dct_qim | 1 | 106 | 0.217 |
| fft_ring>dwt_qim | 1 | 96 | 0.229 |
| fft_ring>fft_ring | 1 | 83 | 0.012 |
| fft_ring>ss_spatial | 1 | 97 | 0.196 |
| single:dct_qim | 0 | 172 | 0.064 |
| single:dwt_qim | 0 | 178 | 0.157 |
| single:fft_ring | 0 | 201 | 0.005 |
| single:ss_spatial | 0 | 187 | 0.053 |
| ss_spatial>dct_qim | 1 | 95 | 0.432 |
| ss_spatial>dwt_qim | 1 | 101 | 0.446 |
| ss_spatial>fft_ring | 1 | 72 | 0.167 |
| ss_spatial>ss_spatial | 1 | 86 | 0.302 |