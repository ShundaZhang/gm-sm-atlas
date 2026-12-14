"""Source-scoped Aigis teaching tables. 'Plus' rows are the round-1 PDFs, not live API ABI."""
CANDIDATE_PDF='https://cdn.jsdelivr.net/gh/ngcc-dev/ngcc-harness@dc66c6cb3c06e75bdea0048e21fa4e13c63f00af/'
PQMAGIC='https://github.com/pqcrypto-cn/PQMagic/blob/05c03afbd226521d9e459e3c43689d4675c056a0/'
AIGIS_TOOLS=[
 ('aigis-paper','Aigis · PKC 2020 / ePrint 2019/510','https://eprint.iacr.org/2019/510','pqc','Original AMLWE, AMSIS and scheme design','阅读原始 AMLWE、AMSIS 和方案设计','Research paper; not the NGCC Plus specifications.','研究论文，不是 NGCC 的 Plus 版规范。'),
 ('aigis-legacy-enc','PQMagic · Aigis-Enc parameters',PQMAGIC+'kem/aigis-enc/std/params.h','pqc','Check all four original-family KEM parameter sets and byte formulas','核对早期系列四组 KEM 参数与字节数公式','Reference implementation path without plus.','不带 plus 的参考实现路径。'),
 ('aigis-legacy-sig','PQMagic · Aigis-Sig parameters',PQMAGIC+'sig/aigis-sig/std/params.h','pqc','Check the original-family signing bounds and encodings','核对早期系列的签名边界和编码','Reference implementation path without plus.','不带 plus 的参考实现路径。'),
 ('aigis-enc-plus','Aigis-Enc+ · NGCC round-1 specification',CANDIDATE_PDF+'kem-01/kem-01-spec.pdf','pqc','Read §§2–5: ARLWE, decoding, implicit rejection, and dimensions','阅读第 2–5 节：ARLWE、解码、隐式拒绝与维度','Public mirror of the submitted PDF; a snapshot, not a published standard.','提交稿 PDF 的公开镜像，仅为版本快照，不是正式标准。'),
 ('aigis-sig-plus','Aigis-Sig+ · NGCC round-1 specification',CANDIDATE_PDF+'sign-01/sign-01-spec.pdf','pqc','Read §§3–5: masks, checks, hints and table sizes','阅读第 3–5 节：掩蔽量、拒绝条件、Hint 与尺寸表','Public mirror of the submitted PDF; not a current ABI guarantee.','提交稿 PDF 的公开镜像，不代表当前实现接口承诺。'),
 ('aigis-pqmagic','PQMagic · algorithms, hash modes and KATs',PQMAGIC+'README_EN.md','pqc','Identify library generation, build options and test vectors','确认库版本、编译选项与已知答案向量','Implementation claims and KATs are not FIPS or GM/T validation.','库文档和已知答案向量不是 FIPS 或 GM/T 认证。'),
 ('aigis-enc-plus-code','PQMagic · Enc+ expanded encoding',PQMAGIC+'kem/aigis-enc-plus/std/params.h','pqc','Compare the expanded key encoding with the submission table','区分展开编码与提交稿的尺寸口径','Pinned implementation snapshot, not an implementation recommendation.','固定的实现快照，不是部署建议。'),
 ('aigis-analysis','Aigis-Enc · independent study (ePrint 2020/036)','https://eprint.iacr.org/2020/036','pqc','Read how assumptions and rounding choices affect comparisons','阅读困难假设和舍入选择怎样影响比较','Studies original Aigis-Enc; do not carry its estimates over to Plus.','分析早期 Aigis-Enc，不能将其估算代入 Plus。'),
]
# Old PQMagic std/params.h: k, η_s, η_e, dt, du, dv.
ENC=((2,4,8,10,10,3),(3,1,4,9,9,4),(3,2,4,10,10,3),(4,3,8,11,11,5))
# FIPS 203 Table 2: k, η1 key/ephemeral, η2 ciphertext error, du, dv.
MLK=((2,3,2,10,4),(3,2,2,10,4),(4,2,2,11,5))
# Old PQMagic std/params.h: q, k, ℓ, η1, η2, β1, β2, γ2, d, ω, qbits,
# bits used to encode secret coefficients s1 and s2. γ1=2^17 for all three.
SIG=((2021377,4,3,2,3,120,175,168448,13,80,21,3,3),
     (3870721,5,4,2,5,120,275,322560,14,96,22,3,4),
     (3870721,6,5,1,5,60,275,322560,14,120,22,2,4))
# FIPS 204 Tables 1 and 2: k, ℓ, η, β, γ1, γ2, τ, ω, pk, sk, signature.
MLD=((4,4,2,78,131072,95232,39,80,1312,2560,2420),
     (6,5,4,196,524288,261888,49,55,1952,4032,3309),
     (8,7,2,120,524288,261888,60,75,2592,4896,4627))
# Enc+ PDF Table 1: n, η_s, η_e, dt,du,dv, pk, ct, ss, log2 failure estimate.
ENC_PLUS=((512,5,6,10,10,4,656,896,16,-145),
          (1024,2,6,10,10,3,1312,1664,32,-145),
          (2048,2,3,10,10,4,2624,3584,64,-157))
# Sig+ PDF Tables 1 and 2: k, ℓ, d, η1,η2, β1,β2, γ1,γ2,γ3, τ,ω, pk, sig.
SIG_PLUS=((2,2,15,1,5,24,120,16384,347648,504000,24,72,928,2015),
          (4,4,15,1,1,44,44,65536,347648,575000,44,176,1824,4533),
          (8,7,13,1,1,118,118,524288,521472,612000,118,102,4672,9134))

def kem_sizes(k,dt,du,dv,secret_bits):
    pk=32+32*k*dt
    return pk, 32*k*secret_bits+pk+64, 32*(k*du+dv), 32

def sig_sizes(row):
    _,k,l,_,_,_,_,_,d,w,qbits,b1,b2=row
    return 32+32*k*(qbits-d),112+32*(l*b1+k*b2+k*d), l*576+w+k+40
