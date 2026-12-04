# Results for `runs/baseline_e9/best.pt`

Seen schemes: ['dct_qim', 'dwt_qim', 'ss_spatial', 'fft_ring'] - unseen: none

Fixed operating point: logit > 1.141 (1% FPR on validation)


## 1 in-distribution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| COCO 256px (seen schemes) | 1000 | 0.872 | 0.222 | 0.032 | 0.292 | 0.028 |

## 2 benign post-processing

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| none | 1000 | 0.885 | 0.244 | 0.036 | 0.348 | 0.032 |
| jpeg95 | 1000 | 0.870 | 0.188 | 0.028 | 0.306 | 0.024 |
| jpeg85 | 1000 | 0.859 | 0.116 | 0.030 | 0.186 | 0.018 |
| jpeg75 | 1000 | 0.850 | 0.142 | 0.014 | 0.160 | 0.016 |
| noise1 | 1000 | 0.878 | 0.196 | 0.044 | 0.338 | 0.032 |
| noise2 | 1000 | 0.867 | 0.164 | 0.040 | 0.344 | 0.038 |
| blur0.5 | 1000 | 0.875 | 0.208 | 0.054 | 0.172 | 0.010 |
| bright | 1000 | 0.833 | 0.162 | 0.052 | 0.242 | 0.024 |

## 3 resolution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| 128px | 1000 | 0.872 | 0.146 | 0.004 | 0.354 | 0.042 |
| 256px | 1000 | 0.872 | 0.222 | 0.032 | 0.292 | 0.028 |
| 384px | 1000 | 0.867 | 0.232 | 0.016 | 0.232 | 0.014 |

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
| clean | 0 | 262 | 0.008 |
| dct_qim>dct_qim | 1 | 27 | 0.370 |
| dct_qim>dwt_qim | 1 | 40 | 0.600 |
| dct_qim>fft_ring | 1 | 43 | 0.163 |
| dct_qim>ss_spatial | 1 | 27 | 0.481 |
| dwt_qim>dct_qim | 1 | 23 | 0.391 |
| dwt_qim>dwt_qim | 1 | 35 | 0.229 |
| dwt_qim>fft_ring | 1 | 32 | 0.188 |
| dwt_qim>ss_spatial | 1 | 32 | 0.312 |
| fft_ring>dct_qim | 1 | 35 | 0.229 |
| fft_ring>dwt_qim | 1 | 39 | 0.231 |
| fft_ring>fft_ring | 1 | 29 | 0.034 |
| fft_ring>ss_spatial | 1 | 32 | 0.156 |
| single:dct_qim | 0 | 57 | 0.035 |
| single:dwt_qim | 0 | 59 | 0.102 |
| single:fft_ring | 0 | 71 | 0.014 |
| single:ss_spatial | 0 | 51 | 0.059 |
| ss_spatial>dct_qim | 1 | 31 | 0.452 |
| ss_spatial>dwt_qim | 1 | 21 | 0.619 |
| ss_spatial>fft_ring | 1 | 25 | 0.160 |
| ss_spatial>ss_spatial | 1 | 29 | 0.172 |