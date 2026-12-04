# Results for `runs/adv_eps1/best.pt`

Seen schemes: ['dct_qim', 'dwt_qim', 'ss_spatial', 'fft_ring', 'nmp_freq', 'svd_qim', 'dct_svd'] - unseen: none

Fixed operating point: logit > 1.126 (1% FPR on validation)


## 1 in-distribution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| COCO 256px (seen schemes) | 3000 | 0.812 | 0.072 | 0.002 | 0.085 | 0.019 |

## 2 benign post-processing

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| none | 3000 | 0.831 | 0.061 | 0.007 | 0.112 | 0.020 |
| jpeg95 | 3000 | 0.817 | 0.048 | 0.010 | 0.108 | 0.021 |
| jpeg85 | 3000 | 0.818 | 0.063 | 0.011 | 0.027 | 0.005 |
| jpeg75 | 3000 | 0.815 | 0.063 | 0.033 | 0.023 | 0.000 |
| noise1 | 3000 | 0.818 | 0.065 | 0.006 | 0.167 | 0.031 |
| noise2 | 3000 | 0.793 | 0.051 | 0.001 | 0.045 | 0.009 |
| blur0.5 | 3000 | 0.820 | 0.104 | 0.018 | 0.082 | 0.007 |
| bright | 3000 | 0.808 | 0.069 | 0.006 | 0.086 | 0.012 |

## 3 resolution

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| 128px | 3000 | 0.805 | 0.054 | 0.003 | 0.140 | 0.031 |
| 256px | 3000 | 0.812 | 0.072 | 0.002 | 0.085 | 0.019 |
| 384px | 3000 | 0.805 | 0.041 | 0.001 | 0.059 | 0.014 |

## 5 cross-domain (PACS)

| condition | n | AUC | TPR@1%FPR | TPR@0.1%FPR | TPR @fixed thr | FPR @fixed thr |
|---|---|---|---|---|---|---|
| art_painting | 800 | 0.774 | 0.083 | 0.013 | 0.188 | 0.052 |
| cartoon | 800 | 0.848 | 0.045 | 0.007 | 0.035 | 0.010 |
| photo | 800 | 0.716 | 0.045 | 0.013 | 0.168 | 0.052 |
| sketch | 800 | 0.828 | 0.140 | 0.020 | 0.068 | 0.007 |

## 6 adversarial (fraction of re-watermarked images still flagged)

| attack | detected |
|---|---|
| clean positives detected | 0.120 |
| PGD-10 eps=0.5/255 | 0.000 |
| PGD-10 eps=1.0/255 | 0.000 |
| PGD-10 eps=2.0/255 | 0.000 |

## Per watermark-combination (in-distribution, fraction flagged as re-watermarked)

| combo | label | n | flagged |
|---|---|---|---|
| clean | 0 | 762 | 0.000 |
| dct_qim>dct_qim | 1 | 37 | 0.000 |
| dct_qim>dct_svd | 1 | 35 | 0.029 |
| dct_qim>dwt_qim | 1 | 27 | 0.333 |
| dct_qim>fft_ring | 1 | 32 | 0.094 |
| dct_qim>nmp_freq | 1 | 25 | 0.000 |
| dct_qim>ss_spatial | 1 | 32 | 0.188 |
| dct_qim>svd_qim | 1 | 32 | 0.000 |
| dct_svd>dct_qim | 1 | 32 | 0.000 |
| dct_svd>dct_svd | 1 | 24 | 0.000 |
| dct_svd>dwt_qim | 1 | 34 | 0.147 |
| dct_svd>fft_ring | 1 | 40 | 0.000 |
| dct_svd>nmp_freq | 1 | 26 | 0.000 |
| dct_svd>ss_spatial | 1 | 31 | 0.032 |
| dct_svd>svd_qim | 1 | 25 | 0.000 |
| dwt_qim>dct_qim | 1 | 38 | 0.289 |
| dwt_qim>dct_svd | 1 | 35 | 0.229 |
| dwt_qim>dwt_qim | 1 | 23 | 0.261 |
| dwt_qim>fft_ring | 1 | 38 | 0.158 |
| dwt_qim>nmp_freq | 1 | 31 | 0.226 |
| dwt_qim>ss_spatial | 1 | 35 | 0.229 |
| dwt_qim>svd_qim | 1 | 23 | 0.174 |
| fft_ring>dct_qim | 1 | 24 | 0.042 |
| fft_ring>dct_svd | 1 | 25 | 0.000 |
| fft_ring>dwt_qim | 1 | 31 | 0.226 |
| fft_ring>fft_ring | 1 | 24 | 0.000 |
| fft_ring>nmp_freq | 1 | 36 | 0.000 |
| fft_ring>ss_spatial | 1 | 51 | 0.039 |
| fft_ring>svd_qim | 1 | 23 | 0.000 |
| nmp_freq>dct_qim | 1 | 36 | 0.000 |
| nmp_freq>dct_svd | 1 | 24 | 0.000 |
| nmp_freq>dwt_qim | 1 | 29 | 0.138 |
| nmp_freq>fft_ring | 1 | 28 | 0.036 |
| nmp_freq>nmp_freq | 1 | 31 | 0.000 |
| nmp_freq>ss_spatial | 1 | 32 | 0.031 |
| nmp_freq>svd_qim | 1 | 23 | 0.000 |
| single:dct_qim | 0 | 106 | 0.038 |
| single:dct_svd | 0 | 116 | 0.000 |
| single:dwt_qim | 0 | 86 | 0.140 |
| single:fft_ring | 0 | 97 | 0.010 |
| single:nmp_freq | 0 | 116 | 0.000 |
| single:ss_spatial | 0 | 115 | 0.096 |
| single:svd_qim | 0 | 102 | 0.000 |
| ss_spatial>dct_qim | 1 | 27 | 0.111 |
| ss_spatial>dct_svd | 1 | 41 | 0.049 |
| ss_spatial>dwt_qim | 1 | 25 | 0.440 |
| ss_spatial>fft_ring | 1 | 33 | 0.121 |
| ss_spatial>nmp_freq | 1 | 20 | 0.100 |
| ss_spatial>ss_spatial | 1 | 32 | 0.062 |
| ss_spatial>svd_qim | 1 | 26 | 0.038 |
| svd_qim>dct_qim | 1 | 33 | 0.091 |
| svd_qim>dct_svd | 1 | 32 | 0.000 |
| svd_qim>dwt_qim | 1 | 39 | 0.205 |
| svd_qim>fft_ring | 1 | 32 | 0.031 |
| svd_qim>nmp_freq | 1 | 30 | 0.000 |
| svd_qim>ss_spatial | 1 | 29 | 0.000 |
| svd_qim>svd_qim | 1 | 29 | 0.000 |