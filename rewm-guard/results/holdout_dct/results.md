# Results for `runs/holdout_dct/best.pt`

Seen schemes: ['dwt_qim', 'ss_spatial', 'fft_ring', 'nmp_freq', 'svd_qim', 'dct_svd'] - unseen: ['dct_qim']

Fixed operating point: logit > 1.277 (1% FPR on validation)


## 1 in-distribution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| COCO 256px (seen schemes) | 3000 | 0.853 | 0.069 | 0.015 | 0.196 | 0.034 |

## 2 benign post-processing

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| none | 3000 | 0.868 | 0.091 | 0.020 | 0.237 | 0.038 |
| jpeg95 | 3000 | 0.848 | 0.101 | 0.037 | 0.289 | 0.063 |
| jpeg85 | 3000 | 0.836 | 0.064 | 0.017 | 0.130 | 0.026 |
| jpeg75 | 3000 | 0.831 | 0.054 | 0.009 | 0.168 | 0.045 |
| noise1 | 3000 | 0.858 | 0.083 | 0.038 | 0.247 | 0.043 |
| noise2 | 3000 | 0.842 | 0.123 | 0.035 | 0.267 | 0.055 |
| blur0.5 | 3000 | 0.852 | 0.062 | 0.008 | 0.139 | 0.025 |
| bright | 3000 | 0.854 | 0.084 | 0.014 | 0.184 | 0.028 |

## 3 resolution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| 128px | 3000 | 0.840 | 0.073 | 0.011 | 0.290 | 0.054 |
| 256px | 3000 | 0.853 | 0.069 | 0.015 | 0.196 | 0.034 |
| 384px | 3000 | 0.854 | 0.087 | 0.017 | 0.123 | 0.015 |

## 4 unseen scheme

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| unseen attacker ['dct_qim'] | 3000 | 0.892 | 0.059 | 0.013 | 0.205 | 0.033 |
| unseen victim+attacker ['dct_qim'] | 3000 | 0.866 | 0.009 | 0.001 | 0.064 | 0.033 |

## 5 cross-domain (PACS)

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| art_painting | 800 | 0.841 | 0.070 | 0.005 | 0.287 | 0.045 |
| cartoon | 800 | 0.883 | 0.160 | 0.070 | 0.140 | 0.007 |
| photo | 800 | 0.801 | 0.085 | 0.000 | 0.215 | 0.025 |
| sketch | 800 | 0.845 | 0.225 | 0.083 | 0.080 | 0.000 |

## 6 adversarial (fraction of re-watermarked images still flagged)

| attack | detected |
|---|---|
| clean positives detected | 0.370 |
| PGD-10 eps=0.5/255 | 0.000 |
| PGD-10 eps=1.0/255 | 0.000 |
| PGD-10 eps=2.0/255 | 0.000 |

## Per watermark-combination (in-distribution, fraction flagged as re-watermarked)

| combo | label | n | flagged |
|---|---|---|---|
| clean | 0 | 762 | 0.000 |
| dct_svd>dct_svd | 1 | 32 | 0.031 |
| dct_svd>dwt_qim | 1 | 46 | 0.174 |
| dct_svd>fft_ring | 1 | 46 | 0.065 |
| dct_svd>nmp_freq | 1 | 47 | 0.064 |
| dct_svd>ss_spatial | 1 | 51 | 0.275 |
| dct_svd>svd_qim | 1 | 36 | 0.056 |
| dwt_qim>dct_svd | 1 | 48 | 0.229 |
| dwt_qim>dwt_qim | 1 | 52 | 0.077 |
| dwt_qim>fft_ring | 1 | 53 | 0.226 |
| dwt_qim>nmp_freq | 1 | 32 | 0.500 |
| dwt_qim>ss_spatial | 1 | 34 | 0.324 |
| dwt_qim>svd_qim | 1 | 43 | 0.256 |
| fft_ring>dct_svd | 1 | 58 | 0.121 |
| fft_ring>dwt_qim | 1 | 40 | 0.225 |
| fft_ring>fft_ring | 1 | 51 | 0.039 |
| fft_ring>nmp_freq | 1 | 42 | 0.071 |
| fft_ring>ss_spatial | 1 | 38 | 0.447 |
| fft_ring>svd_qim | 1 | 38 | 0.158 |
| nmp_freq>dct_svd | 1 | 34 | 0.059 |
| nmp_freq>dwt_qim | 1 | 39 | 0.590 |
| nmp_freq>fft_ring | 1 | 43 | 0.093 |
| nmp_freq>nmp_freq | 1 | 40 | 0.025 |
| nmp_freq>ss_spatial | 1 | 42 | 0.405 |
| nmp_freq>svd_qim | 1 | 26 | 0.000 |
| single:dct_svd | 0 | 129 | 0.008 |
| single:dwt_qim | 0 | 120 | 0.175 |
| single:fft_ring | 0 | 118 | 0.059 |
| single:nmp_freq | 0 | 142 | 0.000 |
| single:ss_spatial | 0 | 112 | 0.188 |
| single:svd_qim | 0 | 117 | 0.009 |
| ss_spatial>dct_svd | 1 | 36 | 0.194 |
| ss_spatial>dwt_qim | 1 | 40 | 0.325 |
| ss_spatial>fft_ring | 1 | 43 | 0.186 |
| ss_spatial>nmp_freq | 1 | 42 | 0.357 |
| ss_spatial>ss_spatial | 1 | 43 | 0.395 |
| ss_spatial>svd_qim | 1 | 31 | 0.419 |
| svd_qim>dct_svd | 1 | 37 | 0.027 |
| svd_qim>dwt_qim | 1 | 45 | 0.333 |
| svd_qim>fft_ring | 1 | 36 | 0.028 |
| svd_qim>nmp_freq | 1 | 45 | 0.044 |
| svd_qim>ss_spatial | 1 | 50 | 0.260 |
| svd_qim>svd_qim | 1 | 41 | 0.049 |