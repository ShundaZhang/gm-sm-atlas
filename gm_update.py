# -*- coding: utf-8 -*-
"""Bilingual research notes and diagrams; no private transcripts are embedded."""
from html import escape
from diagram_core import node, arrow, frame, flow
from catalog import SOURCES

QUANTUM='https://shundazhang.github.io/quantum-pqc-atlas/'
LATTICE='https://shundazhang.github.io/lattice-crypto-atlas/'

def layout(lang, ident, title, lanes, caption, ref, parallel=()):
    """Draw labelled data paths using responsive HTML rather than fixed-width images."""
    body = ''
    for lane_index,(label,steps) in enumerate(lanes):
        parts=[]
        for i,(name, detail) in enumerate(steps):
            if i and lane_index not in parallel:
                parts.append(arrow())
            parts.append(node(escape(name),escape(detail),'accent' if i==len(steps)-1 else ''))
        graph='<div class="viz-two">'+''.join(parts)+'</div>' if lane_index in parallel else flow(parts)
        body+=f'<div class="viz-lane"><p class="viz-lane-label"><strong>{escape(label)}</strong></p>{graph}</div>'
    return frame(lang,ident,title,body,escape(caption),SOURCES[ref][2],SOURCES[ref][0])

def append_lessons(page, lang, add, p, code, table):
    t=lambda en,zh:zh if lang=='zh' else en
    def fig(ident,title,lanes,caption,ref,parallel=()):
        return layout(lang,ident,title,lanes,caption,ref,parallel)
    if page=='ecc-compare':
        add('scalar-example','The same point arithmetic, a different curve and scheme','同一类点运算，不同的曲线与方案',
            'SM2 belongs to ECC. Compare curveSM2 with P-256, SM2 signatures with ECDSA, and exchange protocols separately.',
            'SM2 属于 ECC。曲线参数应拿 curveSM2 与 P-256 比；签名应拿 SM2 签名与 ECDSA 比；密钥交换另行比较。',
            fig('viz-sm2-scalar',t('Forward: double and add. Backward: a discrete logarithm','正向：倍点加点；反向：离散对数'),[
                (t('Forward example · 7 in binary is 111','正向算例 · 7 的二进制是 111'),[('G = (5,1)',t('Start on the toy curve over F₁₇','从 F₁₇ 上的玩具曲线开始')),('2G = (6,3)',t('Double G','对 G 倍点')),('4G = (3,1)',t('Double 2G','对 2G 倍点')),('7G = (0,6)',t('Add 4G + 2G + G','将 4G、2G、G 相加'))]),
                (t('Reverse direction · concept only','反向问题 · 概念'),[('G, Q',t('Both points and the curve are public','曲线和两个点均公开')),('Q = [d]G',t('Finding the scalar d is the ECDLP','求标量 d 是椭圆曲线离散对数问题'))])],
                t('Adapted from the discussion’s forward/backward diagram. These coordinates are a toy calculation, not curveSM2 or P-256.','改绘自讨论中的正向 / 反向关系图。坐标只用于玩具计算，不是 curveSM2 或 P-256 的坐标。'),'nist-curves')
            +code('Teaching curve: y² ≡ x³ + 2x + 2 (mod 17), G=(5,1), n=19\nFor doubling G: λ = (3·5²+2)/(2·1) ≡ 13 (mod 17)\nx(2G)=λ²−2·5 ≡ 6;  y(2G)=λ·(5−6)−1 ≡ 3\n2G=(6,3), 4G=(3,1), 6G=(16,13), 7G=(0,6)')
            +p(t('Division here means multiplication by a modular inverse. Coordinate steps use mod p; scalars and signature equations use the subgroup order n. Double-and-add is a teaching calculation, not permission to branch on secret bits in production.',
                 '这里的除法是乘模逆。点坐标按 p 计算，标量与签名等式按子群阶 n 计算。倍点加点用于讲解数学，不代表生产实现可依据私钥比特走不同分支。'))
            +table([t('Compare at this layer','比较层次'),'SM2',t('NIST ECC examples','NIST ECC 示例')],[
                (t('Domain','曲线域'),t('curveSM2: its own p, a, b, G, n and cofactor','curveSM2 有自己的 p、a、b、G、n 与余因子'),t('P-256 has the same field bit length, not the same point group','P-256 域位数相同，不是同一个点群')),
                (t('Signature data path','签名数据路径'),t('e = SM3(ZA ∥ M); r includes e and x([k]G); verification reconstructs [s]G+[r+s]Q','e = SM3(ZA ∥ M)；r 含 e 和 x([k]G)；验签重建 [s]G+[r+s]Q'),t('ECDSA r is x([k]G) reduced mod n; verification combines [e/s]G+[r/s]Q','ECDSA 的 r 是 x([k]G) 模 n；验签计算 [e/s]G+[r/s]Q')),
                (t('Key exchange','密钥交换'),t('Native SM2 exchange binds identities and static/ephemeral keys; TLS curveSM2 ECDHE is not that exchange.','原生 SM2 密钥交换结合身份与静态 / 临时密钥；TLS 的 curveSM2 ECDHE 不是该交换。'),t('ECDH computes a shared point; a protocol still needs authentication and KDF.','ECDH 算出共享点；协议仍要认证和 KDF。'))])
            +p(t('Switching to another 256-bit curve, changing ZA, or reusing a DER pair (r,s) does not make these schemes interchangeable. Both curveSM2 and P-256 remain classical ECC; changing the curve does not remove the quantum discrete-log problem.',
                 '换成另一条 256 位曲线、修改 ZA 或沿用 DER 的 (r,s) 编码，都不能让两种签名互通。curveSM2 和 P-256 都是经典 ECC；换曲线不消除量子离散对数问题。')),
            ('gb-sm2','nist-curves','nist-dss','tls-sm'))
    elif page=='aes-compare':
        add('round-structures','How Feistel-style and SPN rounds become reversible','Feistel 类结构与 SPN 如何做到可逆',
            'The cipher structure describes how a whole round is wired. A rotation, XOR or S-box is a component, not the structure.',
            '密码结构描述一整轮如何连接。循环移位、异或或 S 盒是组件，不是整体结构。',
            fig('viz-sm4-aes-rounds',t('Two ways to transform the same 128-bit state','同样是 128 位状态，两种轮数据通路'),[
                ('SM4', [('4 × 32',t('Retain and shift X₁,X₂,X₃','保留并移位 X₁、X₂、X₃')),('T = L ∘ τ',t('Mix their XOR and rk through 4 byte substitutions and rotations','将三字与轮密钥的异或送入 4 次字节代换及旋转扩散')),('X₄',t('XOR the result with the old X₀','结果与旧 X₀ 异或得到新字'))]),
                ('AES',[('4 × 4 bytes',t('SubBytes transforms all 16 bytes','SubBytes 对全部 16 字节代换')),('ShiftRows + MixColumns',t('Reorder bytes, then mix within columns','先移行重排，再按列混合')),('AddRoundKey',t('XOR the state and the round key','状态与轮密钥异或'))])],
                t('Redrawn from the Feistel data-path discussion. SM4 uses a four-word generalized Feistel-style update, not a balanced two-half Feistel round. AES has an initial key XOR and omits MixColumns in its last encryption round.','改绘自讨论里的 Feistel 数据通路。SM4 是四字广义 Feistel 类更新，不是平衡的左右两半结构。AES 先做初始轮密钥异或，最后一个加密轮省略 MixColumns。'),'aes')
            +code('Balanced Feistel: (L,R) → (R, L ⊕ F(R,k))\nReverse: (L′,R′) → (R′ ⊕ F(L′,k), L′)\n\nSM4: (X₀,X₁,X₂,X₃) → (X₁,X₂,X₃,X₄)\nX₄ = X₀ ⊕ T(X₁ ⊕ X₂ ⊕ X₃ ⊕ rk)\nRecover X₀ = X₄ ⊕ T(X₁ ⊕ X₂ ⊕ X₃ ⊕ rk)')
            +p(t('SM4 recovers the discarded word by recalculating the same T, not T⁻¹. The final word reversal and reverse round-key order let encryption and decryption share a core. AES inverts the layers in reverse order; it uses inverse byte substitution, row shifts and column mixing where applicable. Neither round count nor Feistel/SPN naming ranks the strength of the ciphers.',
                 'SM4 重新计算同一个 T 就能恢复丢掉的旧字，不用 T⁻¹。结合末尾字序反转与轮密钥逆序，加解密可共用核心。AES 则按逆序还原层，在适用轮中使用逆字节代换、逆移行、逆列混合。轮数和结构名称都不是安全强弱排名。')),
            ('gb-sm4','sm4-draft','aes'))
        add('shared-sbox','What SM4 and AES can share in hardware','SM4 和 AES 在硬件上能共用什么',
            'A shared nonlinear byte core does not make the two ciphers equivalent.','共用非线性字节核心，并不意味着两种分组密码等价。',
            fig('viz-sm4-aes-sbox',t('Wrap an AES byte S-box to compute an SM4 byte S-box','在 AES 字节 S 盒前后加映射，得到 SM4 字节代换'),[
                (t('Byte substitution','字节代换'),[(t('Input affine map','输入仿射映射'),t('Map the SM4 byte into the representation needed by the AES S-box','把 SM4 字节映射到 AES S 盒需要的表示')),('AES S-box',t('GF(2⁸) inversion with its own affine transform','GF(2⁸) 求逆及其仿射变换')),(t('Output affine map','输出仿射映射'),t('Map the result to the SM4 substitution','把结果映射回 SM4 代换'))]),
                (t('Still separate','后续仍各走各的'),[('AES',t('ShiftRows / MixColumns, AES key schedule','移行 / 列混合与 AES 密钥扩展')),('SM4',t('Word rotate/XOR, L for data and L′ for round keys','字旋转 / 异或：数据用 L，轮密钥用 L′'))])],
                t('Redrawn from the shared-S-box discussion. Actual AES instructions also operate on byte lanes and may combine stages; a library must account for these effects.','改绘自讨论中的共享 S 盒图。实际 AES 指令还操作字节位置，可能合并多个阶段；实现时要处理这些附带效果。'),'sm4ni',parallel=(1,))
            +p(t('AES and SM4 both have 128-bit blocks; AES alone defines three key lengths. A four-byte SM4 round and a sixteen-byte AES round are quite different units of work. For performance comparisons record the ISA, library, direction, mode, message size and number of parallel blocks. Hardware acceleration does not by itself protect the surrounding protocol or key schedule.',
                 '两者分组都是 128 位，但只有 AES 定义了三种密钥长度。每轮 4 字节的 SM4 与每轮 16 字节的 AES 不能只按轮数比较性能。做测试时记下指令集、密码库、方向、模式、消息长度及并行分组数。硬件加速不自动保护外围协议或密钥扩展。')),
            ('sm4ni','aes'))
    elif page=='hash-compare':
        add('sha256-datapath','SM3 versus SHA-256: trace one block through both','SM3 与 SHA-256：沿着一个消息块逐段对齐',
            'Both use a 512-bit block, eight 32-bit chaining words, 64 rounds and a 256-bit digest. Follow where the computations diverge.',
            '两者均有 512 位分组、八个 32 位链值字、64 轮和 256 位摘要。真正不同的是这些数据如何流动。',
            fig('viz-hash-expand',t('Look at what each round reads from the schedule','先看每轮从消息调度中读什么'),[
                ('SM3',[('16 × 32 bit',t('Load the same padded block as 16 big-endian words','把填充后的分组读成 16 个大端字')),('W₀…W₆₇',t('Extend with P₁ and rotations','用 P₁ 与旋转扩展')),('Wⱼ  /  W′ⱼ',t('Two inputs: Wⱼ and W′ⱼ = Wⱼ XOR Wⱼ₊₄','两路输入：Wⱼ 与 W′ⱼ = Wⱼ 异或 Wⱼ₊₄'))]),
                ('SHA-256',[('16 × 32 bit',t('Load the block in big-endian words','将分组按大端字读入')),('W₀…W₆₃',t('Extend with small σ functions and word additions','用小 σ 函数与字加法扩展')),('Wⱼ',t('One schedule word enters each round','每轮读入一个调度字'))])],
                t('Adapted from the discussion’s paired expansion diagrams. SM3 needs four extra W words to derive W′ for the last four rounds.','改绘自讨论中的两张并列扩展图。SM3 多扩展的四个 W 字用于最后四轮生成 W′。'),'gb-sm3')
            +fig('viz-hash-feed',t('The outgoing chaining word does not use the same feed-forward','压缩后的链值使用不同前馈'),[
                ('SM3',[('Vᵢ → 64 rounds',t('Initial state Vᵢ feeds the working registers','用 Vᵢ 初始化工作寄存器')),('Vᵢ ⊕ S',t('XOR old chaining state with final working state S','旧链值与末轮工作状态 S 按位异或'))]),
                ('SHA-256',[('Vᵢ → 64 rounds',t('Initial state Vᵢ feeds the working registers','用 Vᵢ 初始化工作寄存器')),('Vᵢ + S mod 2³²',t('Add corresponding 32-bit words independently','对应位置逐字做 32 位模加，不跨字进位'))])],
                t('Adapted from the discussion’s two feed-forward diagrams. SM3 still uses modular additions inside its rounds.','改绘自讨论中的两张前馈图。SM3 的轮函数内部仍有模加，异或指的是最终前馈。'),'sha2')
            +code('SM3:    W′[j] = W[j] ⊕ W[j+4],  j=0…63\nSHA-256: W[j] = σ₁(W[j−2]) + W[j−7] + σ₀(W[j−15]) + W[j−16]  (mod 2³²),  j=16…63\n\nFeed-forward example (one illustrative word, not a test vector):\nV = 0xffffffff, S = 0x00000001\nSM3: V XOR S = 0xfffffffe\nSHA-256: (V + S) mod 2³² = 0x00000000')
            +p(t('SM3 uses FF/GG that change after round 15 and two base T constants rotated by the round index; P₀ transforms the new E branch. SHA-256 uses Ch and Maj throughout, different Σ rotations and 64 round constants. These differences matter to datapath reuse and cryptanalysis; a shared Merkle–Damgård outline does not imply a shared compression core.',
                 'SM3 的 FF/GG 在第 15 轮后切换，两个基常量 T 按轮序旋转，P₀ 作用在新的 E 分支。SHA-256 全程用 Ch、Maj，Σ 旋转也不同，并有 64 个轮常量。它们影响数据通路复用及密码分析；同为 Merkle–Damgård 不意味着共用压缩核心。'),
               t('SHA3-256 is a separate sponge with a 1,600-bit state and 1,088-bit rate. SHAKE256 is an XOF: the caller or profile selects output length; “256” does not say 256 output bits. For authentication use a specified MAC (such as HMAC), not a plain prefix-key hash. Neither equal digest size nor a comparison of reduced-round results proves equal security.',
                 'SHA3-256 则是海绵构造，状态 1,600 位、速率 1,088 位。SHAKE256 是可扩展输出函数：输出长度由调用方或配置指定，名称里的 256 不是固定输出位数。认证请用规定的 MAC（如 HMAC），不要用简单的前缀密钥杂凑。摘要等长、缩减轮实验结果都不能证明两者安全性相同。')),
            ('gb-sm3','sm3-draft','sha2','sha3','hmac'))
    elif page=='pqc':
        add('ngcc','NGCC: where the public evaluation actually stands','NGCC：公开评估走到了哪一步',
            'Status checked 10 December 2026. The New Generation Commercial Cryptography (NGCC) call is a selection process, not a list of approved algorithms.',
            '状态核对于 2026 年 12 月 10 日。新一代商用密码算法全球征集（NGCC）是遴选流程，不是算法批准清单。',
            fig('viz-ngcc-stages',t('Read three milestones separately','三个时间节点，三种不同含义'),[
              (t('ICCS public notices','商用密码标准研究院公告'),[
               ('2025-02-05',t('Global call for public-key, hash and block-cipher proposals','启动公钥、杂凑与分组密码三方向征集')),
               ('2026-09-20',t('Public-key and hash first-round candidate lists','公钥、杂凑首轮候选名单公布')),
               (t('June 2027 · expected','预计 2027 年 6 月'),t('First-round assessment target; not a release date','首轮评估目标；不是标准发布日期'))])],
              t('The first-round entries passed a formal screening and entered evaluation. This is neither a final selection nor a published specification.','通过形式审查后进入首轮评估，不代表最终入选或正式规范已发布。'),'ngcc-pk')
            +table([t('Track','方向'),t('Confirmed public evidence','已核实公开证据'),t('How to read it','阅读边界')],[
                (t('Public-key','公钥'),t('84 first-round entries: 34 signatures, 41 KEMs and 9 key exchanges.','首轮 84 个：34 个数字签名、41 个 KEM、9 个密钥交换。'),t('Examples on the list: Aigis-Sig⁺, Aigis-Enc⁺, DTRU and ADKEX. No ranking or final adoption is implied.','名单示例：Aigis-Sig⁺、Aigis-Enc⁺、DTRU、ADKEX。并不代表排序或最终采纳。')),
                (t('Hash','密码杂凑'),t('35 first-round entries.','首轮 35 个。'),t('Distinct from the 84 public-key entries. A hash proposal is not a KEM or signature.','与 84 个公钥候选分开。杂凑提案不是 KEM 或签名。')),
                (t('Block cipher','分组密码'),t('Separate track in the call; published draft evaluation criteria.','征集公告中单列方向；有公开评估准则征求意见稿。'),t('Do not include this track in the 84+35 public-key/hash count.','不计入公钥与杂凑合计的 84+35。'))])
            +p(t('A Chinese research design, an ICCS candidate, a numbered industry or national standard, an IANA assignment, and an implementation certification are different kinds of evidence. Do not infer one from another, or infer that QKD standards publish a classical PQC algorithm.',
                 '国内研究方案、ICCS 候选、有编号的行业或国家标准、IANA 编号登记以及实现认证是不同证据，不能互相替代。量子密钥分发（QKD）标准也不是经典后量子密码（PQC）算法标准。')),
            ('ngcc-launch','ngcc-pk','ngcc-hash','ngcc-block','sca-standards'))
        add('lms-sm3','LMS-SM3 and HSS-SM3: a new instantiation, not a new construction','LMS-SM3 和 HSS-SM3：新实例化，不是新构造',
            'Research and draft work are publicly documented. In the sources reviewed, we did not verify a numbered, formally published Chinese LMS-SM3/HSS-SM3 standard.',
            '已有公开研究和草案工作。本次核查的公开资料中，未核实到已正式发布、带标准编号的 LMS-SM3/HSS-SM3 国标或行业标准。',
            fig('viz-lms-sm3',t('What stays the same when the hash changes?','换用 SM3 后，哪些东西保持不变？'),[
              (t('Structure retained','保留结构'),[('LM-OTS',t('One message per one-time key','每把一次性密钥签一条消息')),('LMS',t('Merkle tree authenticates many LM-OTS keys','Merkle 树认证多把 LM-OTS 公钥')),('HSS',t('Upper trees sign subordinate LMS public keys','上层树给下层 LMS 公钥签名'))]),
              (t('Profile changes','变化的是实例配置'),[('SM3',t('Instantiate the base hash calls with SM3','用 SM3 实例化底层杂凑调用')),(t('Parameters and wire format','参数与线上编码'),t('Pin digest lengths, typecodes, encodings, validation and vectors','明确摘要长度、类型码、编码、验证与向量'))])],
              t('The 2022 paper is an instantiation of LMS/HSS, not an official NGCC selection. The state problem survives a hash change.','2022 年论文是 LMS/HSS 实例化，不是 NGCC 正式遴选结论。换哈希也不会消除状态问题。'),'lms-sm3-paper')
            +p(t('The 2022 ePrint describes the construction and prototype. UCAS publicly reported its 25 April 2025 workshop on the stateful SM3-based signature draft and subsequent revision. That is evidence of draft work, not proof that a GM/T or GB/T publication has issued. These are separate from the published NGCC first-round lists.',
                 '2022 年 ePrint 给出了方案与原型。国科大公开报道了 2025 年 4 月 25 日围绕基于 SM3 的带状态签名草案开展的研讨及后续修订。这能证明草案工作在推进，不代表已经发布 GM/T 或 GB/T。这条工作线也不等于已公布的 NGCC 首轮候选名单。'),
               t('Replacing the hash primitive is only the first step. A usable profile needs exact domain separation, typecodes and encodings, independent vectors, a security argument for the instantiation, and durable non-reuse of leaf index q across crashes, backups and failover. HSS rotates subordinate trees, but does not eliminate the state requirement.',
                 '替换杂凑是第一步。可互操作的配置还要写清域分离、类型码、编码及验证规则，提供独立测试向量与实例化安全论证，并确保崩溃、恢复备份和切换后不重用叶索引 q。HSS 可更换子树，但不能取消状态管理。'))
            +fig('viz-lms-types',t('Two registries, no standalone hash_type field','两个类型码注册表，不是一个 hash_type 字段'),[
               (t('Interpret the public key','解释公钥'),[('LMS type',t('Binds hash/output length m and tree height h','绑定 H、输出字节数 m 和树高 h')),('LM-OTS type',t('Binds hash/output length n and Winternitz w','绑定 H、输出字节数 n 和 Winternitz 参数 w')),('I ∥ T[1]',t('Public tree ID and root value','公开树标识与根值'))]),
               (t('Verify registration status','核查注册状态'),[(t('IANA assignment','IANA 注册'),t('SHA-256 and SHAKE256 profile families','已列 SHA-256 和 SHAKE256 实例族')),(t('Private use','私有用途'),t('0xDDDDDDDD–0xFFFFFFFF is reserved for private use, not global interop','0xDDDDDDDD–0xFFFFFFFF 保留供私有用途，不保证全局互通'))])],
               t('Both typecodes are 32-bit big-endian values. The IANA registries reviewed do not list an SM3 parameter set. Reject unknown types rather than guessing a hash.', '两个类型码均为 32 位大端值。所查 IANA 注册表未列 SM3 参数组。验证端遇到未知类型应拒绝，不应猜测底层杂凑。'),'lms-iana')
            +p(t('RFC 9858 adds 24-byte and 32-byte SHAKE256 profiles and 24-byte truncated SHA-256 variants; the SHAKE256 name does not fix its output length. Read SP 800-208 separately as a NIST usage profile. Neither document defines LMS-SM3.',
                 'RFC 9858 添加 24 / 32 字节输出的 SHAKE256 配置及 24 字节截断 SHA-256 变体。SHAKE256 名称不固定输出位数。SP 800-208 是另一个 NIST 使用配置；二者都不定义 LMS-SM3。'))
            +p('<a href="'+QUANTUM+('pqc-algorithms.zh.html' if lang=='zh' else 'pqc-algorithms.html')+'#lms-walkthrough">'+t('Read the LM-OTS chain, Merkle path and HSS walkthrough','继续阅读 LM-OTS 哈希链、Merkle 路径与 HSS 演算')+'</a>'),
            ('lms-sm3-paper','lms-sm3-draft','lms-9858','lms-iana','lms-208','sca-standards'))
        add('gmsm','gmsm: implementation, instantiation, prehash, and hybrid exchange','gmsm：标准实现、杂凑实例化、预哈希与混合交换',
            'The upstream development documentation shows four different changes. Do not read a library feature as a new standard.',
            '上游开发文档包含四种不同层次的改动。库支持某项功能，不代表它已成为新标准。',
            table([t('Layer','层次'),t('What gmsm documents','gmsm 文档记载'),t('What does not follow','不能据此推断')],[
              (t('Standard core','标准原语'),t('ML-KEM 512/768/1024, ML-DSA 44/65/87 and 12 SHA2/SHAKE SLH-DSA sets; plus X.509/CMS integrations where documented.','ML-KEM 512/768/1024、ML-DSA 44/65/87，以及 12 个 SHA2/SHAKE SLH-DSA 参数集；并按文档衔接 X.509/CMS。'),t('Not a new Chinese lattice design or proof of certification.','不是新的国产格密码设计，也不是认证证明。')),
              (t('Internal hash instantiation','内部杂凑实例化'),t('SLH-DSA-SM3-128s/128f adapt the internal hash functions while retaining the FORS/WOTS+/hypertree architecture.','SLH-DSA-SM3-128s/128f 改用 SM3 实例化内部杂凑，保留 FORS/WOTS+/超树架构。'),t('Not one of the FIPS 205 parameter sets. A matching signature byte count does not mean interoperation.','不在 FIPS 205 参数集中。签名长度相同也不表示互通。')),
              (t('External prehash','外层预哈希'),t('SM3 can be selected as a message prehash in the upstream HashML-DSA interface.','上游 HashML-DSA 接口可选 SM3 作消息预哈希。'),t('Does not replace ML-DSA’s lattice arithmetic or internal SHAKE functions; an upstream extension is not FIPS 204 approval.','不替换 ML-DSA 的格运算或内部 SHAKE，也不因上游扩展而获 FIPS 204 批准。')),
              (t('Hybrid key establishment','混合密钥建立'),t('SM2MLKEM768 combines classical ECDHE on curveSM2 with ML-KEM-768, not the native SM2 exchange algorithm.','SM2MLKEM768 将 curveSM2 上的经典 ECDHE 与 ML-KEM-768 组合，并非原生 SM2 密钥交换。'),t('Not a replacement for certificate authentication or record AEAD. It does not make a classical SM2 signature post-quantum.','不替代证书认证或记录层 AEAD，也不会把经典 SM2 签名变成抗量子签名。'))])
            +fig('viz-gm-hybrid',t('The hybrid group changes key establishment only','混合组只改变密钥建立层'),[
               (t('Handshake key establishment','握手密钥建立'),[('curveSM2 ECDHE',t('Classical shared secret','经典共享秘密')),('ML-KEM-768',t('Independent PQC contribution','另一路 PQC 秘密'))]),
               (t('Combine the two contributions','合并两路秘密'),[(t('TLS key schedule','TLS 密钥派生'),t('Use the selected group’s specified encoding and combiner','必须用所选组规定的编码和组合方式'))]),
               (t('Check separately','另外分别核对'),[(t('Authentication','认证'),t('Cert chain and negotiation of signature algorithms','证书链与签名算法协商')),(t('Record layer','记录层'),t('AEAD and hash as specified by the negotiated suite','由协商套件规定 AEAD 与杂凑'))])],
               t('The first two primitives are parallel contributions, not successive encryptions. This is a layer diagram, not a complete interoperability profile.','前两个原语是并列贡献，不是对数据依次加密。这是分层图，不是完整互操作配置。'),'tls-sm2-pq',parallel=(0,2))
            +p(t('IANA lists curveSM2MLKEM768 as 4590 (0x11EE), Recommended=N, referencing draft-yang-tls-hybrid-sm2-mlkem-03. The Datatracker labels that individual draft expired; a registry entry does not turn it into an RFC. Check the exact library release, negotiation, peer support, encodings and downgrade behavior before an interoperability decision.',
                 'IANA 将 curveSM2MLKEM768 列为 4590（0x11EE），Recommended=N，指向 draft-yang-tls-hybrid-sm2-mlkem-03。Datatracker 将这份个人草案标为已过期；注册表条目不会把草案变成 RFC。判断互操作性前，应核对具体库版本、协商、对端支持、编码及降级行为。')),
            ('gmsm-pqc','nist-203','nist-204','nist-205','iana-groups','tls-sm2-pq'))
        add('lattice-design','Can a national scheme choose a different lattice?','能不能像选曲线那样，自主选一套格参数？',
            'Yes in principle, but the change affects more than the domain identifier. This is a design comparison, not a claim of an official parameter choice.',
            '原则上可以，但受影响的远不止一个域标识。这里比较设计方式，并不代表官方已经选择了某套参数。',
            fig('viz-lattice-parameters',t('Distinguish structure, parameters and protocol','分清代数结构、参数与协议'),[
              (t('What changes','可能变化的层次'),[(t('Algebra','代数结构'),t('Ordinary, ideal, or module lattice; the ambient ring and relations','普通格、理想格或模格；底层环与关系')),
               (t('Parameters','参数'),t('Degree, modulus, module rank, noise and encoding bounds','多项式次数、模数、模秩、噪声与编码边界')),
               (t('Construction and use','构造与使用'),t('Hardness assumptions, correctness, wire format and security proof','困难性假设、正确性、线上格式与安全论证'))])],
              t('The three layers are not knobs that can be changed independently without reevaluation.','这三层不是独立旋钮；改动任一层都需要复核关联影响。'),'nist-203')
            +code('Shared mathematical shape: Rq = Zq[X]/(X^256+1)\nML-KEM: q = 3329, k = 2 / 3 / 4 by parameter set\nML-DSA: q = 8380417, (k,ℓ) = (4,4) / (6,5) / (8,7)')
            +p(t('Both standards use module lattices; they are not one interchangeable lattice or one scheme. A change can affect correctness (decryption-failure or rejection behavior), attack estimates, NTT and encoding constraints, interoperability and the proof. A different public matrix seed is already normal key generation and is not a new standardized parameter set.',
                 '二者都用模格，但不是可互换的同一套格或同一方案。改参数会影响正确性（如解密失败率或拒绝行为）、攻击成本估计、NTT 与编码约束、互操作性和安全论证。更换公开矩阵种子只是正常密钥生成，不等于新标准参数组。'))
            +p('<a href="'+LATTICE+('learn.zh.html' if lang=='zh' else 'learn.html')+'#module-keys">'+t('Read the module-lattice key example','继续看模格密钥实例')+'</a>'),
            ('nist-203','nist-204','ngcc-pk'))
    elif page=='standards':
        add('pqc-evidence','Track post-quantum status separately','单独追踪抗量子进展',
            'A candidate list, draft, library release, identifier assignment and formally issued standard answer different questions.',
            '候选名单、草案、库版本、编号登记和正式发布的标准回答的是不同问题。',
            p('<a href="pqc'+('.zh' if lang=='zh' else '')+'.html#ngcc">'+t('Read the NGCC timeline, LMS-SM3 and hybrid implementation notes','查看 NGCC 进度、LMS-SM3 和混合实现说明')+'</a>'),
            ('ngcc-pk','ngcc-hash'))
