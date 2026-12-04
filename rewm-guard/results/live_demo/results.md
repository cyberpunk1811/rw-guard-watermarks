# Results for `runs/baseline_e9/best.pt`

Seen schemes: ['dct_qim', 'dwt_qim', 'ss_spatial', 'fft_ring'] - unseen: ['nmp_freq', 'svd_qim', 'dct_svd']

Fixed operating point: logit > 1.141 (1% FPR on validation)


## 1 in-distribution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| COCO 256px (seen schemes) | 200 | 0.857 | 0.210 | 0.190 | 0.250 | 0.020 |

## 2 benign post-processing

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| none | 200 | 0.879 | 0.260 | 0.030 | 0.300 | 0.020 |
| jpeg95 | 200 | 0.866 | 0.090 | 0.020 | 0.250 | 0.030 |
| jpeg85 | 200 | 0.847 | 0.230 | 0.180 | 0.180 | 0.000 |
| jpeg75 | 200 | 0.840 | 0.190 | 0.120 | 0.120 | 0.010 |
| noise1 | 200 | 0.872 | 0.210 | 0.030 | 0.300 | 0.020 |
| noise2 | 200 | 0.859 | 0.240 | 0.020 | 0.280 | 0.030 |
| blur0.5 | 200 | 0.878 | 0.060 | 0.060 | 0.130 | 0.020 |
| bright | 200 | 0.805 | 0.130 | 0.050 | 0.210 | 0.020 |

## 3 resolution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| 128px | 200 | 0.858 | 0.100 | 0.080 | 0.360 | 0.040 |
| 256px | 200 | 0.857 | 0.210 | 0.190 | 0.250 | 0.020 |
| 384px | 200 | 0.842 | 0.170 | 0.060 | 0.140 | 0.010 |

## 4 unseen scheme

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| unseen attacker ['nmp_freq', 'svd_qim', 'dct_svd'] | 200 | 0.802 | 0.040 | 0.020 | 0.050 | 0.020 |
| unseen victim+attacker ['nmp_freq', 'svd_qim', 'dct_svd'] | 200 | 0.564 | 0.000 | 0.000 | 0.000 | 0.020 |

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
| clean | 0 | 52 | 0.019 |
| dct_qim>dct_qim | 1 | 7 | 0.143 |
| dct_qim>dwt_qim | 1 | 9 | 0.667 |
| dct_qim>fft_ring | 1 | 8 | 0.125 |
| dct_qim>ss_spatial | 1 | 7 | 0.429 |
| dwt_qim>dct_qim | 1 | 7 | 0.429 |
| dwt_qim>dwt_qim | 1 | 5 | 0.600 |
| dwt_qim>fft_ring | 1 | 6 | 0.000 |
| dwt_qim>ss_spatial | 1 | 6 | 0.000 |
| fft_ring>dct_qim | 1 | 7 | 0.000 |
| fft_ring>dwt_qim | 1 | 6 | 0.000 |
| fft_ring>fft_ring | 1 | 6 | 0.000 |
| fft_ring>ss_spatial | 1 | 3 | 0.000 |
| single:dct_qim | 0 | 14 | 0.000 |
| single:dwt_qim | 0 | 8 | 0.000 |
| single:fft_ring | 0 | 13 | 0.000 |
| single:ss_spatial | 0 | 13 | 0.077 |
| ss_spatial>dct_qim | 1 | 5 | 0.200 |
| ss_spatial>dwt_qim | 1 | 4 | 1.000 |
| ss_spatial>fft_ring | 1 | 6 | 0.333 |
| ss_spatial>ss_spatial | 1 | 8 | 0.125 |