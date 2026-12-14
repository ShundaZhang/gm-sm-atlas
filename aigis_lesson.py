"""Round-1 context plus versioned, bilingual Aigis teaching notes."""
from html import escape
from math import comb
from diagram_core import arrow, flow, frame, node
from discussion_figures import original_gallery
from aigis_data import AIGIS_TOOLS, ENC, MLK, SIG, MLD, ENC_PLUS, SIG_PLUS, kem_sizes, sig_sizes

REF={entry[0]:(entry[1],entry[2]) for entry in AIGIS_TOOLS}

def add_aigis(lang,add,p,code,table):
    t=lambda en,zh:zh if lang=='zh' else en
    def section(key,en,zh,lede_en,lede_zh,body,refs):
        add(key,en,zh,lede_en,lede_zh,body,refs)
    def fig(key,title,body,caption,source):
        source_label,url=REF[source]
        return frame(lang,key,title,body,escape(caption),url,source_label)
    def original(key,title,asset,caption,source):
        return fig(key,title,original_gallery(lang,(asset,title,caption)),
            t('Arrows show design trade-offs, not guaranteed security gains.','箭头表示设计取舍，不代表一定提高安全性。'),source)
    def scroll(headers,rows):
        return table(headers,[[str(x) for x in row] for row in rows])
    def small(k,l=None):
        return str(k) if l is None else f'{k} × {l}'
    def sub(en,zh):
        return '<h3>'+t(en,zh)+'</h3>'
    suffix='.zh' if lang=='zh' else ''

    body=p(t('The official September 2026 list names Aigis-Enc+ (KEM) and Aigis-Sig+ (digital signature) as first-round candidates in the ICCS Next Generation Commercial Cryptographic Algorithms call. ICCS expected to complete this round in June 2027. Inclusion followed formal screening; it does not mean the assessment has concluded or that either is a published GM/T or GB/T standard.',
             '2026 年 9 月，商用密码标准研究院（ICCS）将 Aigis-Enc+（密钥封装）和 Aigis-Sig+（数字签名）列入新一代商用密码算法全球征集首轮评估名单，公告预计 2027 年 6 月完成首轮评估。通过形式审查、进入首轮，不等于评估结束或已发布 GM/T、GB/T 标准。'))
    body+=scroll([t('Which version?','看的是哪一代？'),t('Key establishment','密钥建立'),t('Signatures','数字签名'),t('How to read it','应怎样理解')],[
        (t('Original design + PQMagic original-family implementation','原始论文及 PQMagic 早期系列'),'Aigis-Enc','Aigis-Sig',t('Study asymmetric secrets/errors, public-key compression and split rejection bounds. The code’s parameters need not match every paper revision.','用来理解秘密与误差的不对称、压缩公钥、分开约束拒绝采样。源码参数不一定等于论文各版。')),
        (t('ICCS round-1 submission','ICCS 首轮候选'),'Aigis-Enc+','Aigis-Sig+',t('Separate designs and encodings. The “+” is part of the candidate name, not a cosmetic suffix.','有独立的设计和编码。「+」是正式候选名称的一部分，不是装饰。')),
        (t('NIST published FIPS','NIST 已发布 FIPS'),'ML-KEM · FIPS 203','ML-DSA · FIPS 204',t('Use the FIPS versions for comparison, not an unspecified Kyber/Dilithium draft.','以最终 FIPS 版本作对照，不混用未注明版本的 Kyber／Dilithium 草案。'))])
    body+=p(t('Aigis is not just a hash swap or a new set of constants. The 2019 work by Jiang Zhang, Yu Yu, Shuqin Fan, Zhenfeng Zhang and Kang Yang (PKC 2020) separated the statistical roles of the secret and the error, and used that freedom to redesign rounding, encoding and signing checks. It stays in the lattice family and does not diversify away the mathematical risk of lattice cryptography.',
             'Aigis 不只是换哈希或改几组常量。张江、郁昱、范淑琴、张振峰、杨糠的 2019 年工作（发表于 PKC 2020）区分了秘密与误差在运算里的统计角色，并用这套设计自由度重做舍入、编码和签名检查。它仍属于格密码，没有消除这一数学家族的共性风险。'))
    body+='<nav class="jump-links" aria-label="'+t('Aigis reading path','Aigis 阅读顺序')+'">'+' '.join(f'<a href="#{key}">{label}</a>' for key,label in (
      ('aigis-amlwe',t('AMLWE / CBD','AMLWE／CBD')),('aigis-enc','Aigis-Enc'),('aigis-sig','Aigis-Sig'),
      ('aigis-plus',t('Round-1 Plus parameters','首轮 Plus 参数')),('aigis-engine',t('SM3 and hardware','SM3 与硬件'))))+'</nav>'
    section('aigis','Aigis: from PKC 2020 to the Plus candidates','Aigis：从早期设计到首轮 Plus 候选',
        'Round-1 evaluation · checked 14 December 2026. Separate research designs, library implementations and candidate specifications.',
        '首轮评估中 · 核对于 2026 年 12 月 14 日。分清研究原型、库实现和候选提交稿。',
        body,('ngcc-pk','aigis-paper','nist-203','nist-204'))

    body=p(t('Think of A as a k × ℓ matrix whose entries are polynomials. The first Aigis designs and both NIST schemes use n=256 and the same defining polynomial X²⁵⁶+1, though their coefficient moduli, rank and sampling differ. The rule X²⁵⁶=−1 makes multiplication a negacyclic convolution: a wrapped coefficient changes sign. Do not extend n=256 to the Plus candidates.',
             '可以把 A 看成 k × ℓ 的矩阵，每个元素是一个多项式。早期 Aigis 与 NIST 两种算法都用 n=256、同样的定义多项式 X²⁵⁶+1，却有不同的系数模数、模秩和采样方法。因为 X²⁵⁶=−1，乘法是负循环卷积：越过 256 后折回，系数要变号。不能把 n=256 套到 Plus 候选上。'))
    body+=code('R_q = Z_q[X] / (X^n + 1)\nA ∈ R_q^(k×ℓ),   s ∈ R_q^ℓ,   e,t ∈ R_q^k\nt = A·s + e  (in R_q)')
    body+=p(t('The public pair (A,t) is supposed to be hard to distinguish from (A,uniform). A is typically regenerated from public seed ρ. Without e, ordinary linear algebra can often recover s when the equations are sufficient and invertible. With e, neither the exact error nor the short secret is given. For AMLWE, s and e may follow different distributions: “asymmetric” describes those roles, not the difference between public and private keys.',
             '公开的 (A,t) 应难以与 (A,均匀随机量) 区分。A 通常由公开种子 ρ 重建。没有 e，方程足够且可逆时可用线性代数求 s；有了 e，既不知道短秘密，也不知道每个误差。AMLWE 允许 s、e 来自不同分布：「非对称」说的是变量分布，不是公钥与私钥的区别。'))
    body+=code('CBD_η = Σ a_i − Σ b_i   (i = 1 … η)\nP[X=x] = C(2η, η+x)/2^(2η),   −η ≤ x ≤ η\nE[X] = 0,   Var[X] = η/2')
    max_eta=4
    # Display all probabilities over the same x-axis. Numbers on bars are exact binomial weights.
    bars=[]
    for eta in (1,2,4):
        cells=[]
        for x in range(-max_eta,max_eta+1):
            numerator=comb(2*eta,eta+x) if abs(x)<=eta else 0
            rate=numerator/2**(2*eta)
            cells.append(f'<span title="{x}: {rate:.6f}" style="display:block;height:{100*rate:.3f}%;align-self:end;background:#23797e;min-height:{1 if rate else 0}px"></span>')
        desc=', '.join(f'{x}: {comb(2*eta,eta+x)}/{2**(2*eta)}' for x in range(-eta,eta+1))
        bars.append(f'<div class="viz-node"><strong>CBD<sub>{eta}</sub></strong>'
                    f'<div role="img" aria-label="{desc}" style="display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:2px;height:6rem">'
                    +''.join(cells)+'</div><small>'+t('From −4 to +4; same probability scale','横轴 −4 至 +4，纵轴概率同尺度')+'</small></div>')
    body+=fig('viz-aigis-cbd',t('CBD: the same sampler, different spread','CBD：采样规则一样，分布宽度不同'),
        '<div class="viz-lane">'+flow(bars)+'</div>',
        t('CBD₁ has probabilities ¼, ½, ¼ at −1, 0, +1. The zero probabilities for CBD₂ and CBD₄ are 6/16 and 70/256. A wider distribution is not just a different uniform range.',
          'CBD₁ 在 −1、0、+1 的概率分别是 ¼、½、¼。CBD₂ 和 CBD₄ 在 0 的概率分别为 6/16 和 70/256。分布变宽不是把均匀取值范围改大。'),'aigis-paper')
    body+=p(t('ML-KEM-768 uses CBD₂ for both KeyGen vectors. The original Aigis-Enc-2 code uses CBD₁ for s and ephemeral r, CBD₄ for e,e₁,e₂. In ML-KEM-512, the two KeyGen vectors both use η₁=3, but the ciphertext errors use η₂=2; do not generalize “same distribution” across all ML-KEM variables.',
             'ML-KEM-768 密钥生成的两个向量都用 CBD₂。早期 Aigis-Enc-2 对 s 和临时 r 用 CBD₁，对 e、e₁、e₂ 用 CBD₄。ML-KEM-512 密钥生成的 s、e 都用 η₁=3，但密文误差用 η₂=2，不能一概说 ML-KEM 所有噪声都同分布。'))
    section('aigis-amlwe','What asymmetric actually means: AMLWE and CBD','AMLWE：不对称的到底是什么？',
        'Keep the same noisy equation; change how different unknowns are drawn.',
        '带误差的等式不变，秘密和误差的抽样规则分开设计。',
        body,('aigis-paper','aigis-legacy-enc','nist-203'))

    body=p(t('This first derivation follows the original-family module construction, not the Plus bit decoder. The sender makes u from the public matrix and a fresh short r; v combines the noisy public-key value with the same r and embeds the message. In the subtraction, the large common term cancels. Each remaining coefficient must land closer to its intended encoding than to the other one.',
             '先用早期系列的模格构造推导，不混入 Plus 的按位解码。发送方用公开矩阵和新抽的短向量 r 生成 u；v 用同一个 r 乘带误差的公钥量，再叠加消息。解密做一次减法，大项抵消；各系数要落在对应消息的判决区间里。'))
    body+=code('t = As + e\nu = Aᵀr + e₁;   v = tᵀr + e₂ + Encode(m)\nv − sᵀu = Encode(m) + eᵀr − sᵀe₁ + e₂\n\nLet δ_x = Decompress(Compress(x)) − x.\nReconstructed residual = eᵀr − sᵀe₁ + e₂ + δ_tᵀr − sᵀδ_u + δ_v')
    body+=original('viz-aigis-enc-noise',t('Why smaller secrets can help a compressed KEM','为什么秘密幅度变小，有利于压缩 KEM？'),'aigis-enc-noise',
        t('The smaller r and s reduce the terms multiplying public-key and u rounding errors. A wider e can make one distribution harder to distinguish, but increases some residual terms. Actual hardness and honest-decryption failure are joint parameter checks.',
          'r、s 较小，有利于减轻公钥和 u 舍入误差的影响；增大误差可能使分布更难区分，也可能推高某些残余噪声项。安全性与诚实解密的失败率都要用完整参数重新分析。'),'aigis-paper')
    body+=p(t('Compress uses a rounded rescaling from q residues to 2ᵈ buckets, not bit truncation. For instance with teaching q=17, d=3, x=7 rounds to 3 in the compressed alphabet, then back to 6; the reconstruction error is −1. ML-KEM’s public coefficients use exact 12-bit packing (not the ciphertext quantizer); Aigis-Enc-2 sends 9-bit buckets for each public coefficient even though q=7681 needs 13 uncompressed bits.',
             '压缩是把 q 个剩余类舍入到 2ᵈ 个桶，不是直接掐掉低位。玩具例：q=17、d=3、x=7，缩放后舍入为 3，再恢复为 6，重建误差 −1。ML-KEM 的公钥系数用 12 位无损编码；Aigis-Enc-2 的模数 7681 原本需 13 位，却只发每系数 9 位的量化结果。'))
    body+=p(t('A KEM does not encrypt an application payload. Its FO-style wrapper derives an internal message and encryption randomness tied to the public key, transmits a ciphertext and shares a derived secret. On decapsulation, recover the internal message, re-encrypt and check it; implicit rejection chooses a secret-derived fallback for an invalid ciphertext. The exact hash inputs differ across versions and from ML-KEM. Use the scheme’s own encoding and validation rules.',
             'KEM 不直接加密业务数据。FO 类封装把内部消息、加密随机性与公钥绑定，发送密文并共享派生秘密。解封装恢复内部消息、重新加密并核对；密文无效时以隐式拒绝选择由本地秘密派生的备用值。不同版本和 ML-KEM 的具体哈希输入并不相同，格式与校验规则必须各按自己的规范。'))
    body+=sub('Compare parameters and encoded objects','逐组对照参数与编码对象')
    rows=[]
    for mode,(k,dt1,de,du,dv) in zip((512,768,1024),MLK):
        rows.append((f'ML-KEM-{mode}',3329,k,f'{dt1} / {dt1}',de,t('12 exact','12 无损'),f'{du} / {dv}',*kem_sizes(k,12,du,dv,12)))
    for mode,(k,eta1,eta2,dt,du,dv) in enumerate(ENC,1):
        rows.append((f'Aigis-Enc-{mode}',7681,k,f'{eta1} / {eta2}',eta2,dt,f'{du} / {dv}',*kem_sizes(k,dt,du,dv,13)))
    body+=scroll([t('Set','参数组'),'q','k','η(s) / η(e)','η(e₁,e₂)','dₜ','dᵤ / dᵥ','PK (B)','SK (B)','CT (B)','SS (B)'],rows)
    body+=code('PK = 32 + 256·k·d_t / 8\nML-KEM-768: 32 + 3·256·12/8 = 1,184 B\nAigis-Enc-2: 32 + 3·256·9/8 = 896 B\nAigis-Enc-2 CT: 256·(3·9 + 4)/8 = 992 B')
    body+=p(t('KEM SK here means the expanded encoded decapsulation key, not a seed stored by an API. For the original PQMagic KEM it packs the secret vector, public key, hash of the public key and rejection secret. The formulas reproduce encodings; they do not equate security categories even for equal k. The older independent analysis also shows why alternate rounding/parameter choices change the result.',
             'SK 指展开编码的解封装密钥，不是某个 API 保存的种子。早期 PQMagic KEM 的 SK 包括编码秘密向量、公钥、公钥摘要与隐式拒绝秘密。公式只算编码字节数；即使 k 一样，也不表示安全类别相同。已有独立分析比较了不同舍入和参数选择。'))
    section('aigis-enc','Aigis-Enc: where compression changes the design','Aigis-Enc：公钥量化怎样改变 KEM？',
        'Follow the cancellation, then account for rounding and the decryption boundary.',
        '先看大项如何抵消，再把舍入误差和解码边界算进去。',
        body,('aigis-paper','aigis-legacy-enc','aigis-analysis','nist-203'))

    body=p(t('Aigis-Sig and ML-DSA share the Fiat–Shamir-with-aborts pattern. KeyGen expands public seed ρ to A, sets t=As₁+s₂ and splits it into t₁·2ᵈ+t₀; PK carries (ρ,t₁), while the packed SK includes (ρ,K,tr,s₁,s₂,t₀), with signing seed K and public-key digest tr. The high/low split on w below instead uses step 2γ₂; it is a different operation from rounding t by 2ᵈ.',
             'Aigis-Sig 和 ML-DSA 同属带拒绝机制的 Fiat–Shamir 签名。建钥用公开种子 ρ 展开 A，算 t=As₁+s₂ 并拆为 t₁·2ᵈ+t₀；公钥存 (ρ,t₁)，私钥编码含 (ρ,K,tr,s₁,s₂,t₀)，K 是签名种子，tr 是公钥摘要。下面按 2γ₂ 分解 w，与建钥按 2ᵈ 分解 t 不是一回事。'))
    body+=code('Sign:    μ binds PK and message; derive a fresh mask y for each trial\n         w = Ay;  c ← Challenge(μ, HighBits(w))\n         z = y + c·s₁,  r₀ = LowBits(w − c·s₂)   [original-family view]\n         Check ||z||∞ < γ₁−β₁, low-part bound and hint budget; otherwise retry; send (z, challenge, hint)\nVerify:  u = Az − c·2^d·t₁ = w − c·s₂ + c·t₀\n         Restore the committed high bits using the hint, recompute challenge, check bounds')
    body+=p(t('The challenge is a sparse polynomial derived from the message-bound transcript, rather than chosen by a verifier. The private mask y is never sent. The hint records small changes needed to recover the commitment’s high bits without t₀. For example with a toy bin size 8: w=26 gives (3,2), while a correction of +3 yields 29, which rounds to high part 4. A hint can restore 3; it does not disclose the full low part. Encoding and wraparound rules are scheme-specific.',
             '挑战从绑定消息的记录派生，是稀疏多项式，不由验签端另选。掩蔽向量 y 不发送。Hint 只指示如何修正高位，使验签不必知道 t₀。玩具例：桶宽 8，w=26 拆为 (3,2)；净修正 +3 得到 29，舍入高位变成 4。Hint 可以把它改回 3，不用公开完整低位。具体编码和回绕以各自方案为准。'))
    body+=original('viz-aigis-sig-noise',t('s₁ and s₂ affect different signing checks','s₁ 与 s₂ 影响的是两道不同的检查'),'aigis-sig-noise',
        t('With a deliberately wide y, the verifier receives z, not y or s₁. The z check discards the boundary where adding cs₁ could expose the shift; a separate low-part check keeps cs₂ from changing the committed high bits. Smaller s₁ alone does not guarantee a shorter encoding—the choice of γ₁, ℓ and the hint format also matters.',
          '验签方只收到 z，不收到较宽的掩蔽量 y 或 s₁。z 检查剔除加 cs₁ 后可能泄露偏移的边界；另有低位检查，防止 cs₂ 改变承诺的高位。s₁ 变短不保证编码变短，还要看 γ₁、ℓ 和 Hint 格式。'),'aigis-paper')
    body+=p(t('Read β₁ and β₂ as separate margins for the response and the low-part test. ML-DSA-65 draws both secrets from [−4,4] and uses one β=196 for those two margins. The original Aigis-Sig-2 uses [−2,2] and [−5,5] with β₁=120 and β₂=275. β₂ is a specified algorithm margin, not necessarily the simple worst-case product τη₂.',
             'β₁、β₂ 是响应检查和低位检查各自的余量。ML-DSA-65 两个秘密都取 [−4,4]，两处都用 β=196；早期 Aigis-Sig-2 则用 [−2,2] 和 [−5,5]，余量分别为 120、275。β₂ 是该算法规定的余量，不一定等于简单最坏情况乘积 τη₂。'))
    body+=sub('AMSIS: short does not have to mean equally short in every block','AMSIS：各块不必共用一个「短」的标准')
    body+=code('MSIS:   find x ≠ 0 with A·x = 0 (mod q),  ||x||∞ ≤ B\nAMSIS:  A = [A₁ | A₂],   x = (x₁,x₂)\n        A₁·x₁ + A₂·x₂ = 0 (mod q),  ||x₁||∞ ≤ B₁,  ||x₂||∞ ≤ B₂')
    body+=p(t('In two dimensions a uniform coefficient bound is a square; independent bounds can make it a rectangle. A candidate vector must still satisfy the modular equation. AMSIS is a family of block-constrained short-solution problems, not just a different name for a lattice basis. AMLWE relates to hiding the noisy key relation; AMSIS models short relations used in the unforgeability analysis. The equations above are intuition, not the full proof.',
             '画成二维，统一系数上界是正方形；给不同块各自设界，可能变成长方形。并不是落在框里就行，还必须满足模方程。AMSIS 是分块约束的短解问题族，不是换了个格基的名字。AMLWE 关系到带噪公钥是否隐藏秘密关系；AMSIS 用于分析通过校验的短关系与不可伪造性。以上是直觉，不是完整证明。'))
    body+=sub('Compare signing bounds and encoded sizes','逐组比较签名边界与编码尺寸')
    rows=[]
    for mode,(k,l,eta,beta,g1,g2,tau,w,pk,sk,sz) in zip((44,65,87),MLD):
        rows.append((f'ML-DSA-{mode}',8380417,small(k,l),f'{eta} / {eta}',f'{beta} / {beta}',g1,g2,tau,w,pk,sk,sz,pk+sz))
    for i,row in enumerate(SIG,1):
        q,k,l,e1,e2,b1,b2,g2,d,w,*_=row
        pk,sk,sz=sig_sizes(row)
        rows.append((f'Aigis-Sig-{i}',q,small(k,l),f'{e1} / {e2}',f'{b1} / {b2}',131072,g2,60,w,pk,sk,sz,pk+sz))
    body+=scroll([t('Set','参数组'),'q','k × ℓ','η₁ / η₂','β₁ / β₂','γ₁','γ₂','τ','ω','PK (B)','SK (B)',t('SIG (B)','签名 (B)'),'PK + SIG (B)'],rows)
    body+=code('Original Aigis-Sig-2: PK = 32 + 5·256·(22−14)/8 = 1,312 B\nSIG = 4·576 + (96+5) + (32+8) = 2,445 B')
    body+=p(t('All rows here use n=256. τ is challenge weight, ω the hint budget, γ₁ sets the mask/response scale, and 2γ₂ is the commitment decomposition step. In the original Aigis packing example, the signature is response coefficients (576 B per polynomial), hint fields and a 40-byte challenge representation; this is not ML-DSA’s challenge encoding. The size table is not a strength or speed ranking.',
             '上表全部 n=256。τ 是挑战非零项数，ω 是 Hint 预算，γ₁ 控制掩蔽向量与响应的幅度，2γ₂ 是承诺分解的步长。早期 Aigis 的示例签名由响应多项式（每个 576 字节）、Hint 字段与 40 字节挑战编码组成，不是 ML-DSA 的挑战编码。表格不能用来给强度和速度排名。'))
    section('aigis-sig','Aigis-Sig: signatures, hints and asymmetric short solutions','Aigis-Sig：响应、Hint 与非对称短解',
        'Trace the message to the challenge and the response back to the commitment.',
        '沿着消息找到挑战，再看验签怎样从响应重建承诺。',
        body,('aigis-paper','aigis-legacy-sig','nist-204'))

    body=sub('Enc+: larger rings, one polynomial per operand','Enc+：换成更大的环，运算对象各是一条多项式')
    body+=p(t('The round-1 Enc+ is not the original n=256, q=7681 matrix KEM with an upgraded label. It uses asymmetric Ring-LWE (ARLWE, module rank 1) with q=3329 and n=512, 1024 or 2048, and discusses a semi-uniform variant for its rounded public data. It keeps asymmetric noise, public-key quantization and an FO-style KEM wrapper. A given plaintext bit contributes to four coefficients in the submitted parameter sets; decoding uses their combined centered distance rather than a separate one-bit decision on each coefficient. This improves noise tolerance at the cost of fewer raw message bits per polynomial.',
              '首轮 Enc+ 并不是 n=256、q=7681 的矩阵 KEM 改名。它改用非对称 Ring-LWE（ARLWE，可理解为模秩 1），q=3329，n=512、1024 或 2048；对经过舍入的公开数据另讨论半均匀分布下的假设。它仍保留非对称噪声、量化公钥与 FO 类封装。提交稿的每位明文占四个系数，解码用这些系数合起来的中心距离作判决，不逐个系数独立判位。代价是同一多项式可容纳的原始消息位数较少。'))
    body+=code('Enc+ ring relation: t = a·s + e\nExample: n=512, 128 plaintext bits, spread each bit over j, j+128, j+256, j+384\nDecapsulation: decode → derive candidate key and coins → re-encrypt → select candidate or fallback')
    body+=scroll([t('Enc+ set','Enc+ 参数组'),'n','ηs / ηe','dₜ / dᵤ / dᵥ','PK (B)','CT (B)','SS (B)',t('log₂ honest failure estimate','诚实解密失败估计 log₂')],[
        (f'Aigis-Enc+-{n}',n,f'{es} / {ee}',f'{dt} / {du} / {dv}',pk,ct,ss,fail)
        for n,es,ee,dt,du,dv,pk,ct,ss,fail in ENC_PLUS])
    body+=p(t('Values are from Enc+ submission Table 1. The short SK values printed there (16/32/64 B) must not be used as expanded decapsulation-key sizes: the KeyGen tuple also includes the PKE secret, public key, public-key digest and rejection secret. For example, the pinned PQMagic Enc+-512 implementation allocates 768 + 656 + 2·16 = 1,456 B for this expanded key. The failure figures are the submitters’ numerical estimates under stated assumptions, not empirical rates or a certification.',
             '数据取自 Enc+ 提交稿表 1。该表的 SK 栏只列 16／32／64 字节，不能拿来当展开后的解封装密钥长度：建钥定义的元组还含 PKE 私钥、公钥、公钥摘要和拒绝秘密。例如所链接的 PQMagic 版 Enc+-512 给展开密钥分配 768＋656＋2·16＝1,456 字节。解密失败率是提交方在给定假设下的数值估算，不是实测或认证。'))
    body+=sub('Sig+: a different ring and stricter hint bookkeeping','Sig+：换用另一组环参数，细化 Hint 约束')
    body+=p(t('Sig+ retains the noisy public-key relation, rejection and hints, but n grows to 512 and q becomes 4,171,777. Its first parameter set samples s₁ and s₂ from different ranges; sets II and III both use η₁=η₂=1. Do not infer that every Plus mode uses unequal widths. The snapshot additionally bounds the reconstructed low-part correction with γ₃ and limits both the total hints and the number in each 64-coefficient block. The signature carries the challenge seed rather than the original PQMagic challenge representation.',
             'Sig+ 保留带噪公钥关系、拒绝采样和 Hint，但 n 提到 512，q 改为 4,171,777。只有 I 组的 s₁、s₂ 按不同范围采样；II、III 的 η₁=η₂=1，不能笼统说 Plus 每组都用不等幅秘密。提交稿增加 γ₃ 来约束重建的低位修正量；Hint 既限制总数，也约束每 64 个系数的块。签名携带挑战种子，而不是早期 PQMagic 的挑战表示。'))
    body+=scroll([t('Sig+ set','Sig+ 参数组'),'k × ℓ','d','η₁ / η₂','β₁ / β₂','γ₁','γ₂','γ₃','τ','ω','PK (B)',t('SIG (B) submitted size','提交稿签名 (B)')],[
        (f'Aigis-Sig+-{mode}',small(k,l),d,f'{es} / {ee}',f'{bs} / {be}',g1,g2,g3,tau,omega,pk,sz)
        for mode,(k,l,d,es,ee,bs,be,g1,g2,g3,tau,omega,pk,sz) in zip(('I','II','III'),SIG_PLUS)])
    body+=p(t('Values are from Sig+ submission Tables 1–2; neither this table nor the Enc+ table is a claim about every code revision. A reference design, its proof, the implementation and a protocol profile need separate review. In particular, verify correct implicit rejection, a unique signature encoding, strict input validation and consistent handling across builds. A valid known-answer vector cannot establish these properties on its own.',
             '数据取自 Sig+ 提交稿表 1–2。两张候选表都不是对后续每个源码版本的承诺。数学构造、安全论证、实际实现与协议配置要分别评审；尤其要验证隐式拒绝、签名编码唯一性、严格的输入校验及各构建配置的行为一致性。单组已知答案向量不能证明这些属性。'))
    section('aigis-plus','What actually entered NGCC: the two Plus proposals','首轮评估的两个 Plus 提交稿具体改了什么？',
        'Use the dated round-1 submission tables. The published candidate list, a reference implementation and an issued standard are different evidence.',
        '只引用首轮提交稿的参数表。候选公告、参考实现与正式发布的标准是三种不同证据。',
        body,('ngcc-pk','aigis-enc-plus','aigis-sig-plus','aigis-enc-plus-code','sca-standards'))

    body=sub('Is Aigis just ML-KEM with SM3?','Aigis 是不是把 ML-KEM 的杂凑换成 SM3？')
    body+=p(t('No. Changing a hash backend does not change the lattice relation, while changing noise, packing and reconstruction is a scheme-level change. The two Plus round-1 PDFs describe Keccak-family defaults, with length-specific hash/XOF instantiations. PQMagic separately documents SM3 and SHAKE build paths and versioned KATs. Do not assume that its general build flag applies to every candidate profile, or that the ICCS auxiliary functions and the SHAKE configuration produce the same bytes.',
             '不是。换杂凑后端不会改变格关系；改变噪声、压缩和重建才是构造层的改动。两份 Plus 首轮提交稿的默认配置使用 Keccak 家族，并针对长度分别定义杂凑和 XOF。PQMagic 另有 SM3／SHAKE 构建路径及分版本的 KAT；通用编译选项不一定适用于每个候选配置，ICCS 辅助函数与 SHAKE 配置也不应假定输出相同。'))
    body+=p(t('SM3 has a 32-byte digest; SHAKE can squeeze a prescribed number of bytes. A replacement needs a specified expansion and domain separation, plus exact seed inputs, sampling streams, lengths and test vectors. A modified ML-KEM using SM3-derived internals is not FIPS 203 ML-KEM. Aigis with an SM3 instantiation is not thereby standardized in China.',
             'SM3 是 32 字节定长摘要；SHAKE 可按要求挤出指定长度。更换组件要定义扩展办法、域分离、确切的种子输入、采样流、长度和测试向量。将 ML-KEM 的内部组件替换为 SM3 派生组件后，不再是原 FIPS 203 实例；Aigis 使用 SM3 也不会因此成为国密标准。'))
    body+=sub('A programmable engine: share arithmetic, isolate the profiles','可复用硬件：共享算子，不混用算法配置')
    body+=fig('viz-aigis-engine',t('An NTT engine is not the whole algorithm','一个 NTT 引擎不是整套算法'),
        flow([node(t('Algorithm profile','算法配置'),t('n, q, rank, transform schedule, bounds, hashes','n、q、模秩、变换调度、边界与杂凑')),
              arrow(),node(t('Shared lattice datapath','共用格运算数据通路'),t('Modular butterflies, multiplication, coefficient memory','模蝶形、模乘、系数存储'),'accent'),
              arrow(),node(t('Versioned codecs and checks','独立版本的编码与检查'),t('Pack, decode, validate, and apply the scheme’s rejection logic','打包、解码、校验，执行对应方案的拒绝逻辑'))]),
        t('Changing only q cannot alter the factorization, the multiplication kernel, memory footprint or key encoding. In hardware the API and profile controller must change too.',
          '只修改 q 不会自动改变分解方式、基乘、存储容量和密钥编码；还要更改硬件的接口与配置控制。'),'aigis-paper')
    body+=scroll([t('Block','模块'),t('What can be shared','可复用的部分'),t('What must be parameterized or changed','需要适配的部分')],[
      ('NTT / INTT',t('Butterflies, scheduling hardware, polynomial RAM','蝶形算子、调度硬件、多项式 RAM'),t('Roots, stage count, coefficient order, inverse scaling and base multiplication','单位根、层数、系数顺序、逆变换缩放、基乘')),
      (t('Modular arithmetic','模运算'),t('Add/subtract, Montgomery or Barrett multipliers','加减和 Montgomery／Barrett 运算单元'),t('Modulus-specific constants, operand widths and reduction bounds','对应模数的常量、操作数位宽和约减边界')),
      (t('Sampling and hash','采样与杂凑'),t('Residue rejection, CBD and supported hash blocks','剩余类拒绝采样、CBD 和受支持的杂凑模块'),t('Separate η channels, transcript tags, expansion counter and bit stream','分开的 η 通道、域标签、扩展计数器及比特流')),
      (t('Compression and validation','压缩与校验'),t('Round, pack, compare, bound and select primitives','舍入、打包、比较、边界检查和选择算子'),t('Quantizer widths, hint layout, signature checks and implicit-rejection policy','量化位数、Hint 格式、验签规则及隐式拒绝策略'))])
    body+=code('ML-KEM:      q−1 = 3328 = 13·256; no primitive 512th root in F_q\nAigis-Enc:   q−1 = 7680 = 15·512; primitive 512th roots exist\nAigis-Enc+:  q=3329 again, but n=512/1024/2048 and the submission uses a partial dimension-128 transform')
    body+=p(t('A full scalar-point negacyclic transform for degree n needs a primitive 2n-th root. ML-KEM splits X²⁵⁶+1 into 128 quadratic factors over Z₃₃₂₉ and multiplies pairs in those degree-two components. Original Aigis-Enc can use a full transform because 512 divides 7680. Enc+ shares the small modulus with ML-KEM but not its polynomial-degree or multiplication schedule. Sig+ also describes using sparse small-polynomial multiplication alongside NTT for suitable products.',
             'n 次环若想逐点做标量负循环变换，需要 2n 阶本原单位根。ML-KEM 在 Z₃₃₂₉ 上把 X²⁵⁶+1 分成 128 个二次因子，变换域里对系数对做基乘。早期 Aigis-Enc 因 512 整除 7680，可做完整变换。Enc+ 虽与 ML-KEM 共用小模数，多项式次数和乘法调度并不相同。Sig+ 还描述了针对合适的乘积把稀疏小系数多项式乘法与 NTT 配合使用。'))
    body+=p(t('Evaluation checklist: record the exact variant and commit, compare at a stated attack-cost model, account for decryption failures or rejection retries, verify canonical encodings and side-channel behavior, and benchmark the same platform and build options. Published NIST standards and candidate evaluations answer different questions. Smaller objects, an available implementation or the absence of a known direct Shor reduction do not establish equal security or readiness for deployment.',
             '评估建议：记录准确变体与提交版本，按同一攻击成本模型比较，把诚实解密失败或签名重试计入，核查规范编码与侧信道表现，在同一平台和编译配置下测性能。FIPS 正式发布与 ICCS 候选评估是两回事。对象更短、有可用代码，或没有已知的直接 Shor 解法，都不等于等强或可部署。'))
    body+=p(f'<a href="https://shundazhang.github.io/lattice-crypto-atlas/learn{suffix}.html#module-keys">'+t('Continue: module-lattice key example','延伸：模格密钥算例')+'</a> · '
        f'<a href="https://shundazhang.github.io/quantum-pqc-atlas/pqc-algorithms{suffix}.html#mlkem-worked">'+t('Compare the ML-KEM walkthrough','对照：ML-KEM 逐步计算')+'</a>')
    section('aigis-engine','SM3, NTT and engineering reuse','SM3、NTT 与硬件复用',
        'An arithmetic core can be shared. A parameter set, encoding and hash profile must stay bound to its algorithm.',
        '算子可以共用；参数集、字节编码与杂凑配置必须跟算法绑定。',
        body,('aigis-pqmagic','nist-203','nist-204','aigis-enc-plus','aigis-sig-plus','aigis-analysis'))
