# Results for `runs/holdout_fft/best.pt`

Seen schemes: ['dct_qim', 'dwt_qim', 'ss_spatial', 'nmp_freq', 'svd_qim', 'dct_svd'] - unseen: ['fft_ring']

Fixed operating point: logit > 1.645 (1% FPR on validation)


## 1 in-distribution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| COCO 256px (seen schemes) | 3000 | 0.867 | 0.119 | 0.024 | 0.185 | 0.020 |

## 2 benign post-processing

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| none | 3000 | 0.884 | 0.113 | 0.028 | 0.211 | 0.022 |
| jpeg95 | 3000 | 0.867 | 0.139 | 0.034 | 0.201 | 0.024 |
| jpeg85 | 3000 | 0.850 | 0.075 | 0.027 | 0.147 | 0.023 |
| jpeg75 | 3000 | 0.846 | 0.087 | 0.007 | 0.247 | 0.050 |
| noise1 | 3000 | 0.878 | 0.104 | 0.025 | 0.206 | 0.027 |
| noise2 | 3000 | 0.862 | 0.109 | 0.021 | 0.227 | 0.035 |
| blur0.5 | 3000 | 0.862 | 0.096 | 0.009 | 0.058 | 0.006 |
| bright | 3000 | 0.872 | 0.097 | 0.021 | 0.158 | 0.020 |

## 3 resolution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| 128px | 3000 | 0.856 | 0.070 | 0.004 | 0.208 | 0.035 |
| 256px | 3000 | 0.867 | 0.119 | 0.024 | 0.185 | 0.020 |
| 384px | 3000 | 0.868 | 0.097 | 0.023 | 0.102 | 0.011 |

## 4 unseen scheme

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| unseen attacker ['fft_ring'] | 3000 | 0.821 | 0.051 | 0.008 | 0.086 | 0.015 |
| unseen victim+attacker ['fft_ring'] | 3000 | 0.589 | 0.005 | 0.001 | 0.007 | 0.015 |

## 5 cross-domain (PACS)

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| art_painting | 800 | 0.853 | 0.077 | 0.035 | 0.193 | 0.020 |
| cartoon | 800 | 0.874 | 0.205 | 0.043 | 0.145 | 0.010 |
| photo | 800 | 0.825 | 0.140 | 0.055 | 0.135 | 0.010 |
| sketch | 800 | 0.832 | 0.185 | 0.062 | 0.100 | 0.003 |

## 6 adversarial (fraction of re-watermarked images still flagged)

| attack | detected |
|---|---|
| clean positives detected | 0.250 |
| PGD-10 eps=0.5/255 | 0.000 |
| PGD-10 eps=1.0/255 | 0.000 |
| PGD-10 eps=2.0/255 | 0.000 |

## Per watermark-combination (in-distribution, fraction flagged as re-watermarked)

| combo | label | n | flagged |
|---|---|---|---|
| clean | 0 | 762 | 0.001 |
| dct_qim>dct_qim | 1 | 52 | 0.269 |
| dct_qim>dct_svd | 1 | 48 | 0.292 |
| dct_qim>dwt_qim | 1 | 34 | 0.235 |
| dct_qim>nmp_freq | 1 | 32 | 0.375 |
| dct_qim>ss_spatial | 1 | 53 | 0.340 |
| dct_qim>svd_qim | 1 | 43 | 0.209 |
| dct_svd>dct_qim | 1 | 46 | 0.174 |
| dct_svd>dct_svd | 1 | 32 | 0.062 |
| dct_svd>dwt_qim | 1 | 51 | 0.137 |
| dct_svd>nmp_freq | 1 | 47 | 0.106 |
| dct_svd>ss_spatial | 1 | 46 | 0.196 |
| dct_svd>svd_qim | 1 | 36 | 0.056 |
| dwt_qim>dct_qim | 1 | 40 | 0.225 |
| dwt_qim>dct_svd | 1 | 36 | 0.167 |
| dwt_qim>dwt_qim | 1 | 43 | 0.047 |
| dwt_qim>nmp_freq | 1 | 42 | 0.119 |
| dwt_qim>ss_spatial | 1 | 43 | 0.256 |
| dwt_qim>svd_qim | 1 | 31 | 0.258 |
| nmp_freq>dct_qim | 1 | 39 | 0.436 |
| nmp_freq>dct_svd | 1 | 34 | 0.088 |
| nmp_freq>dwt_qim | 1 | 42 | 0.143 |
| nmp_freq>nmp_freq | 1 | 40 | 0.025 |
| nmp_freq>ss_spatial | 1 | 43 | 0.186 |
| nmp_freq>svd_qim | 1 | 26 | 0.000 |
| single:dct_qim | 0 | 120 | 0.083 |
| single:dct_svd | 0 | 129 | 0.000 |
| single:dwt_qim | 0 | 112 | 0.062 |
| single:nmp_freq | 0 | 142 | 0.000 |
| single:ss_spatial | 0 | 118 | 0.085 |
| single:svd_qim | 0 | 117 | 0.017 |
| ss_spatial>dct_qim | 1 | 40 | 0.225 |
| ss_spatial>dct_svd | 1 | 58 | 0.190 |
| ss_spatial>dwt_qim | 1 | 38 | 0.316 |
| ss_spatial>nmp_freq | 1 | 42 | 0.071 |
| ss_spatial>ss_spatial | 1 | 51 | 0.373 |
| ss_spatial>svd_qim | 1 | 38 | 0.237 |
| svd_qim>dct_qim | 1 | 45 | 0.311 |
| svd_qim>dct_svd | 1 | 37 | 0.027 |
| svd_qim>dwt_qim | 1 | 50 | 0.100 |
| svd_qim>nmp_freq | 1 | 45 | 0.044 |
| svd_qim>ss_spatial | 1 | 36 | 0.139 |
| svd_qim>svd_qim | 1 | 41 | 0.073 |