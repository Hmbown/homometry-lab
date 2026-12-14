'use strict';

(() => {
  const SVG_NS = 'http://www.w3.org/2000/svg';
  const TAU = Math.PI * 2;
  const STICK_COLORS = ['', '#ff8e72', '#f6cf65', '#6be8cb', '#86b7ff', '#f090c0', '#f7f3e6'];
  const NOTE_NAMES = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭', 'A', 'B♭', 'B'];
  const TARGET_PEAKS = diffractionPeaks(SHAPE_A);
  const ORBIT_A = dihedralOrbit(SHAPE_A, 12);
  const ORBIT_B = dihedralOrbit(SHAPE_B, 12);

  // =========================================================================
  // BILINGUAL COPY (English + idiomatic Simplified Chinese)
  // Zero em-dashes or spaced en-dashes in generated copy.
  // =========================================================================
  const I18N = {
    en: {
      pageTitle: 'Homometry Lab',
      brand: 'Homometry Lab',
      navSticks: 'Six sticks',
      navEar: 'Ear and X-ray',
      navHistory: 'Four fields',
      navSwitches: 'Switches',
      navTriangles: 'When triangles tie',
      navWatch: 'Films and evidence',
      soundOn: 'Sound on',
      soundOff: 'Muted',
      langSwitch: '简体中文',
      heroTitle: 'Six sticks. Two shapes.',
      heroSub: 'Take this four-cornered shape apart without bending a stick, and the exact same six lengths snap together into a different shape.',
      thStick: 'Stick',
      thSpan: 'Steps',
      thInA: 'In A',
      thInB: 'In B',
      sticksHoverHint: 'Hover or tap any row to trace that stick in both shapes.',
      shapeA: 'Shape A',
      takeApart: 'Take apart',
      shapeB: 'Shape B',
      overlayAB: 'Compare A and B',
      hearBoth: 'Hear both shapes',
      printSticks: 'Print cutout sticks',
      sayA: 'Shape A: corners at 0, 1, 4, and 6. Every distance from 1 to 6 appears once.',
      sayApart: 'Six sticks of six different lengths. Nothing bends or stretches.',
      sayB: 'Shape B: corners at 0, 1, 3, and 7. Exact same six sticks, different shape.',
      sayOverlay: 'Ghosting A over B: no rotation or mirror image turns one into the other. Blue and rose cross in A, and meet at a corner in B.',
      sayStickTrace: (d, aPair, bPair) => `Stick ${d} (${d} ${d === 1 ? 'step' : 'steps'}): joins ${aPair[0]} and ${aPair[1]} in A, moves to ${bPair[0]} and ${bPair[1]} in B.`,

      earTitle: 'Your ear catches what an X-ray misses',
      earIntro: 'Place an identical atom at each corner and repeat the 12-step row into a model crystal. An X-ray diffraction detector only sees pairwise distances, so A and B leave identical bright spots. Put a piano key under each site instead: only B closes three sticks into a C minor chord.',
      rowA: 'Row A',
      rowB: 'Row B',
      modePiano: 'Piano',
      modeRhythm: 'Rhythm',
      playChord: 'Play chord',
      stopRhythm: 'Stop rhythm',
      playRhythm: 'Play rhythm loop',
      liftDb: 'Lift D♭ to hear C minor',
      editIdle: 'Tap any filled site, then an empty site, to move an atom. Try forging a second crystal that hits every gold mark.',
      editPending: (note) => `Moving ${note}: tap an empty site on the clock, or tap ${note} again to cancel.`,
      diffTitle: 'Simulated X-ray diffraction',
      diffScore: (n) => `${n} of 11 peaks match`,
      diffMatchA: 'Every diffraction peak matches Row A. Switch to Row B and watch the bars refuse to move.',
      diffMatchB: 'All 11 peaks match Row A, even though no rotation or mirror flip turns A into this arrangement.',
      diffMiss: 'Moving this atom shifts the pairwise gaps, so the diffraction pattern changes right away.',
      peak6Label: 'Order 6 wave sum',
      peak6Readout: (re, intensity) => `amplitude ${re >= 0 ? '+' : ''}${re}, intensity ${intensity}`,
      triadTitle: 'Where the 3, 4, and 5 sticks meet',
      triadExplainB: 'The 3, 4, and 5 step sticks close into a triangle on C, E♭, and G. Lift D♭ and C minor stands alone.',
      triadExplainA: 'In A, the 3, 4, and 5 step sticks form an open path touching all four notes. No major or minor triad exists here.',
      triadExplainFound: 'Three occupied sites share gaps 3, 4, and 5, closing into a major or minor triad.',
      triadExplainNone: 'No three sites in your current row share the 3, 4, and 5 step triangle.',
      triadNone: '0 matching triangles',
      triadFound: (list) => `Closed triangle: ${list}`,
      forgePrompt: 'Challenge: drag the four sites from A to find a different arrangement that matches all 11 gold peaks.',
      forgeFound: 'You forged a homometric twin: identical diffraction peaks, different structure, and a hidden triad inside.',
      forgeA: 'This is Row A (or a rotation or mirror of A). Move the atoms to break out of A while keeping all 11 peaks locked.',

      histTitle: 'Four fields hit the same wall',
      histLead: 'Whenever science tries to rebuild a hidden structure from pairwise distances alone, it runs into this exact blind spot. A distance list counts how often each gap occurs, and forgets which pairs share a corner.',
      h1Title: 'Crystals and bixbyite',
      h1Body: 'Linus Pauling and M. D. Shappell encounter distinct atomic arrangements in the mineral bixbyite that fit the same X-ray scattering data. In 1939, A. L. Patterson names this ambiguity homometry.',
      h2Title: 'Chords and the Z-relation',
      h2Body: 'Music theorists Milton Babbitt, Howard Hanson, and Allen Forte catalog chords by their pairwise intervals and discover non-equivalent twins with identical interval vectors. Music and crystallography do not formally connect the two until Callender and Hall in 2007.',
      h3Title: 'DNA fragment mapping',
      h3Body: 'Cutting DNA strands with restriction enzymes yields a multiset of fragment lengths, known as the turnpike problem. Lemke, Skiena, and Smith show how homometric site maps produce identical gels.',
      h4Title: 'AI force fields and cryo-EM',
      h4Body: 'Pozdnyakov et al. (2020) prove that standard 2- and 3-body atomic descriptors in machine-learning chemistry have exact homometric blind spots. Maffettone et al. (2024) show pair-distribution fitting fails on disordered materials without extra priors.',
      histHonesty: 'A real-world caveat: exact homometry rarely fools routine single-crystal X-ray refinement today, because real crystals contain different chemical elements and rigid bonding geometry. The blind spot bites hardest where only distance histograms or low-order local summaries are available.',

      swTitle: 'Flip a switch, keep every distance',
      swIntro: 'Four dots give a pair of twins. Can ambiguity keep growing? In our signed-trinomial construction, each independent switch reverses one algebraic layer and doubles the number of look-alike rows without changing a single pairwise distance.',
      dotsPerRow: 'Dots per row',
      switchLabel: (i) => `Switch ${i}`,
      origRow: 'Original',
      yourRow: 'Switched',
      swStatus: (idx, total, pairsCount, isZero) =>
        `Arrangement ${idx} of ${total}: all ${pairsCount} pairwise distances match${isZero ? ' (same as original)' : ''}.`,
      swGapNote: (g, m) => `Distance ${g}: ${m} ${m === 1 ? 'pair' : 'pairs'} in each row.`,
      pickGapHint: 'Select any distance below. Gold arcs mark every pair that far apart in both rows.',

      c4Title: 'Break a four-way tie with two triangles',
      c4Intro: 'Wrap the 17-dot, two-switch rows onto four 47-position circles. All 136 pair distances agree on every circle. Pick a hidden target and test two triangle counts.',
      c4New: 'New hidden circle',
      c4Clue: (step, on, val) => on ? `${step}-step triangles: ${val} found` : `Count ${step}-step triangles`,
      c4Solved: (letter) => `Circle ${letter} identified.`,
      c4Left: (n) => `${n} circles still fit`,
      c4MsgStart: 'Toggle either triangle clue to eliminate circles that do not match the hidden target.',
      c4MsgTwo: 'Two circles still tie on that triangle shape. Turn on the second triangle clue to break the tie.',
      c4MsgDone: (letter) => `Only Circle ${letter} survives both triangle counts.`,
      c4StateHit: 'Match',
      c4StatePoss: 'Possible',
      c4StateOut: 'Ruled out',
      c4Scope: 'Chaining 22 of these switches yields 4,194,304 arrangements of 768,398,401 points each, all sharing one distance list. On a straight line, our in-house proof shows two fixed triangle counts separate every depth of this family. Those counts are exact nine-digit integers computed from known coordinates, not experimental measurements.',

      tieTitle: 'Even counting every triangle can fail',
      tieIntro: 'Triangles broke the four-dot chord and our entire Pell family. Does triple information always win? No. These two nine-dot circles on an 18-step ring match on all 36 pair distances and on every single one of their 84 triangles across all 27 triangle shapes.',
      tieOrder3: 'Inspect triangles (all 27 shapes)',
      tieOrder4: 'Inspect four-in-a-row',
      tiePickShape: 'Triangle shape',
      tieShapeOption: (shape, count) => `Gaps (${shape.replaceAll('-', ', ')}) · ${count} in each`,
      tieCountTri: (n) => `${n} ${n === 1 ? 'triangle' : 'triangles'}`,
      tieCountRun: (n) => `${n} ${n === 1 ? 'group of four' : 'groups of four'}`,
      tieVerdict3: (shape, n) => `Exact tie (${n} vs. ${n}) for triangle gaps (${shape.replaceAll('-', ', ')}). Every one of the 27 shapes ties.`,
      tieVerdict4: 'Four consecutive occupied sites occur twice in A (overlapping at 0 and 1) and only once in B (at 0). Four-point vision breaks the tie.',
      tieBreakBtn: 'Test four-in-a-row',
      tieBackBtn: 'Back to all 27 triangles',

      watchTitle: 'Watch, verify, and test the claims',
      clipFull: 'Full film (4m 46s)',
      clipSwitch: 'Switch clip (22s)',
      filmDescFull: 'Four dots, six distances: connects the stick puzzle, rhythm loops, X-ray wave interference, C minor on the piano, doubling switches, and the 18-step triangle tie.',
      filmDescSwitch: 'A 22-second standalone clip showing how moving two dots out of seven leaves all 21 pairwise distances untouched.',
      filmSwitchLangNote: 'Switching the page language above switches the film between English and Simplified Chinese.',
      colClaim: 'Result',
      colStatus: 'Status',
      colScope: 'Honest scope',
      ledger: [
        ['Four-dot homometry, Z-related chords, 3-body ties', 'Classical', 'Pauling & Shappell (1930), Patterson (1939), Forte (1973), Childs (2006), Callender & Hall (2007), Radcliffe & Scott (1998), Pozdnyakov et al. (2020), Maffettone et al. (2024).'],
        ['Pell switch family on every large circle and prime', 'Proved (in-house)', 'Uniform Ω(n^0.78644) lower bound for all large moduli including primes. Wider range than Lemke, Skiena & Smith (n^0.8107 on 13^k), lower exponent. Not externally peer-reviewed.'],
        ['Two triangle counts separate all Pell depths on a line', 'Proved (in-house)', 'Computer-assisted proof for the engineered Pell family on a line and sufficiently large circles. Uses exact integer counts from known positions.'],
        ['Two triangle counts for 4,194,304 candidates (depth 23)', 'Computed', 'Independently checked in Python and C++ on the first prime circle. Whether two counts suffice at every depth on the first prime circle remains open.'],
      ],
      links: [
        ['Reproduce every check', 'REPRODUCE.md'],
        ['42-position third arrangement', 'results/2026-12-12-third-arrangement/explore.html'],
        ['128-candidate decoder', 'results/2026-12-12-minimum-measurements/explore.html'],
        ['Research notes and Lean lemmas', 'notes/'],
        ['GitHub repository', 'https://github.com/Hmbown/homometry-lab'],
      ],
      footerDisclosure: 'AI tools assisted with the mathematics, code, verification, and presentation. Written proofs received internal adversarial reviews and have not undergone external peer review. We make no claim of historical priority.',
      printTitle: 'Six sticks, two shapes (Homometry Lab)',
      printInstr: 'Cut out the six sticks below. Lay them on the 12-position clock so each stick joins two marks and all six meet at four corners. Shape A uses 0, 1, 4, 6. Shape B uses 0, 1, 3, 7.',
    },

    zh: {
      pageTitle: '同距实验室 · Homometry Lab',
      brand: '同距实验室',
      navSticks: '六根木棍',
      navEar: '耳朵与 X 射线',
      navHistory: '四个领域',
      navSwitches: '倍增开关',
      navTriangles: '三角形打平',
      navWatch: '影片与验算',
      soundOn: '声音开启',
      soundOff: '已静音',
      langSwitch: 'English',
      heroTitle: '六根木棍，两种形状。',
      heroSub: '把这四个点连成的图形拆开，一根也不弯、一根也不改，原封不动的六段长度还能拼出另一种完全不同的形状。',
      thStick: '木棍',
      thSpan: '跨度',
      thInA: '在图形 A',
      thInB: '在图形 B',
      sticksHoverHint: '悬停或点击任意一行，追踪同一根木棍在两种形状里的去向。',
      shapeA: '图形 A',
      takeApart: '拆开木棍',
      shapeB: '图形 B',
      overlayAB: '叠放对比',
      hearBoth: '听听两个和弦',
      printSticks: '打印实体裁剪纸模',
      sayA: '图形 A：四个顶点落在 0、1、4、6。从 1 到 6 的每种距离恰好各出现一次。',
      sayApart: '六根长短各异的木棍，没有任何一根被弯曲或拉伸。',
      sayB: '图形 B：四个顶点落在 0、1、3、7。还是这六根木棍，拼出了截然不同的形状。',
      sayOverlay: '把 A 叠在 B 上：无论旋转还是翻转，都无法重合。蓝棍和粉棍在 A 里交叉，在 B 里却共用一个顶点。',
      sayStickTrace: (d, aPair, bPair) => `长度 ${d}（跨 ${d} 格）：在 A 中连接 ${aPair[0]} 与 ${aPair[1]}，在 B 中移到了 ${bPair[0]} 与 ${bPair[1]}。`,

      earTitle: '你的耳朵能听出 X 射线看不见的差别',
      earIntro: '把四个顶点换成周期重复的同种原子。理想 X 射线衍射只取决于原子对之间的距离，所以 A 和 B 的光斑完全重合。可把 12 个位置换成钢琴键，只有 B 把三根木棍闭合成了 C 小三和弦。',
      rowA: '排列 A',
      rowB: '排列 B',
      modePiano: '钢琴和弦',
      modeRhythm: '节拍循环',
      playChord: '弹奏当前和弦',
      stopRhythm: '停止节拍',
      playRhythm: '播放节拍循环',
      liftDb: '松开降 D，听出 C 小三和弦',
      editIdle: '点击一个实心点再点击空位，自由挪动原子。试试看能不能在保持 11 道金色刻度全亮的前提下，拼出另一种晶体。',
      editPending: (note) => `正在移动 ${note}：点击钟面上任意空位放下，或再次点击 ${note} 取消。`,
      diffTitle: '模拟 X 射线衍射图样',
      diffScore: (n) => `11 个衍射峰匹配 ${n} 个`,
      diffMatchA: '所有衍射峰与排列 A 完全一致。切换到排列 B，看看柱高和光斑是不是纹丝不动。',
      diffMatchB: '11 个衍射峰全部吻合，但这既不是 A 的平移，也不是 A 的镜像翻转。',
      diffMiss: '挪动原子改变了成对距离，衍射光斑立刻随之变化。',
      peak6Label: '第 6 级衍射波叠加',
      peak6Readout: (re, intensity) => `振幅 ${re >= 0 ? '+' : ''}${re}，光强 ${intensity}`,
      triadTitle: '跨度 3、4、5 的三根木棍怎么连接',
      triadExplainB: '跨度 3、4、5 的三条连线恰好闭合成 C、E♭、G 三角形。松开降 D 键，剩下的就是纯净的 C 小三和弦。',
      triadExplainA: '在 A 中，这三条边首尾连成一条折线，碰到了全部四个音，形不成任何大三或小三和弦。',
      triadExplainFound: '当前排列中有三个音共享 3、4、5 步距，构成了一个大三或小三和弦。',
      triadExplainNone: '当前排列里没有三个音能闭合成 3、4、5 三角形。',
      triadNone: '0 个闭合三角形',
      triadFound: (list) => `闭合三和弦：${list}`,
      forgePrompt: '小挑战：从排列 A 出发挪动原子，找到一种不同构却同样完美吻合全部 11 道金色刻度的排列。',
      forgeFound: '你找到了同距孪生体：衍射图样分毫不差，结构截然不同，而且里面藏着一个三和弦。',
      forgeA: '这仍是排列 A（或它的旋转、翻转）。继续挪动原子，在锁死全部 11 个峰的前提下逃出 A。',

      histTitle: '四个领域撞上了同一堵墙',
      histLead: '只要科学试图只靠“成对距离”还原隐藏结构，就会撞上这同一个盲区。距离清单记住了每种间隔出现多少次，却忘掉了哪些边共用同一个顶点。',
      h1Title: '晶体与方铁锰矿',
      h1Body: '1930 年，鲍林（Linus Pauling）与 Shappell 在解析方铁锰矿时发现不同原子排布能给出相同的 X 射线散射结果。1939 年，帕特森（A. L. Patterson）将这种现象命名为同距性（homometry）。',
      h2Title: '和弦与 Z 关系',
      h2Body: '音乐理论家巴比特（Babbitt）、汉森与福特（Forte）用成对音程向量给和弦分类，独立发现了音程清单完全相同却听感迥异的 Z 关系和弦。直到 2007 年 Callender 与 Hall 才正式指出两者是同一数学对象。',
      h3Title: 'DNA 酶切图谱',
      h3Body: '用限制性内切酶不完全切割 DNA，只能量出所有片段的长度集合，即著名的收费站问题。Lemke、Skiena 与 Smith 指出，同距点集意味着不同的切点图谱会产生一模一样的电泳条带。',
      h4Title: 'AI 分子力场与冷冻电镜',
      h4Body: 'Pozdnyakov 等人（2020）证明，机器学习化学中常用的二体与三体原子特征存在精确的同距盲区。Maffettone 等人（2024）指出，无序材料的对分布函数拟合若缺少先验约束，同样会陷入同距歧义。',
      histHonesty: '现实边界说明：在现代常规单晶 X 射线解析中，精确同距很少直接造成错误结构，因为真实晶体有不同原子种类与键长约束。真正受困于这一盲区的，是只掌握距离直方图或低阶局部特征的场景，如无序材料与原子图神经网络。',

      swTitle: '拨动开关，全部距离纹丝不动',
      swIntro: '四个点能产生一对孪生体，这种歧义能无限放大吗？在我们构造的符号三项式族里，每多加一个独立开关，就翻转一层代数因子，让同距排列数量翻倍，而所有点对距离清单分毫不差。',
      dotsPerRow: '每排点数',
      switchLabel: (i) => `开关 ${i}`,
      origRow: '原始排列',
      yourRow: '拨动后',
      swStatus: (idx, total, pairsCount, isZero) =>
        `第 ${idx} 种（共 ${total} 种）：全部 ${pairsCount} 对距离完全吻合${isZero ? '（已回到原始排列）' : ''}。`,
      swGapNote: (g, m) => `相距 ${g} 格：两排各有 ${m} 对点。`,
      pickGapHint: '点选下方任意距离，金色弧线会同时标出两排里所有相距这么远的点对。',

      c4Title: '用两种三角形拆解四选一僵局',
      c4Intro: '把 17 点、双开关的四组排列卷到 47 等分圆周上。四个圆的全部 136 对距离完全相同。选定隐藏目标，用两种三角形计数把它揪出来。',
      c4New: '换一个隐藏圆',
      c4Clue: (step, on, val) => on ? `步长 ${step} 三角形：命中 ${val} 个` : `统计步长 ${step} 三角形`,
      c4Solved: (letter) => `锁定目标：圆 ${letter}。`,
      c4Left: (n) => `还有 ${n} 个圆符合线索`,
      c4MsgStart: '打开上方任意一条三角形线索，排除计数不符的候选圆。',
      c4MsgTwo: '仅靠这一种三角形仍有两圆打平。打开第二条线索就能彻底区分。',
      c4MsgDone: (letter) => `只有圆 ${letter} 同时满足两次三角形计数。`,
      c4StateHit: '锁定',
      c4StatePoss: '候选',
      c4StateOut: '排除',
      c4Scope: '把这类开关串到 22 个，就能得到 4,194,304 种各含 768,398,401 个点的排列，共享同一份距离清单。在直线上，我们的内部证明给出两条固定三角形规则可区分该族每一层。但这些计数是从已知坐标算出的精确九位整数，并非物理仪器可直接测得的量。',

      tieTitle: '就算数遍所有三角形，依然可能打平',
      tieIntro: '三角形分开了四音和弦，也分开了整个 Pell 开关族。那只要数三角形就万无一失吗？并非如此。下面这两个 18 等分圆上的 9 点排列，不仅 36 对距离完全一致，84 个三角形按 27 种形状逐一清点，每一种也全都打平。',
      tieOrder3: '检查三角形（全部 27 种）',
      tieOrder4: '检查连续四点',
      tiePickShape: '选择三角形形状',
      tieShapeOption: (shape, count) => `圆周间隔 (${shape.replaceAll('-', ', ')}) · 各 ${count} 个`,
      tieCountTri: (n) => `${n} 个匹配三角形`,
      tieCountRun: (n) => `${n} 组连续四点`,
      tieVerdict3: (shape, n) => `形状 (${shape.replaceAll('-', ', ')}) 打平（${n} 对 ${n}）。把全部 27 种三角形逐个看遍，无一例外全部打平。`,
      tieVerdict4: '滑过连续四格窗口：左边 A 有两组（从 0 和 1 开始，彼此重叠），右边 B 只有一组（从 0 开始）。四点结构终于打破僵局。',
      tieBreakBtn: '改用连续四点检验',
      tieBackBtn: '回到 27 种三角形',

      watchTitle: '观看影片，亲手验算',
      clipFull: '完整影片（4 分 46 秒）',
      clipSwitch: '开关短片（22 秒）',
      filmDescFull: '四点六距：从六根木棍、节拍循环、X 射线干涉、钢琴上的 C 小三和弦，一路讲到倍增开关与 18 等分圆上的三角形打平。',
      filmDescSwitch: '22 秒独立片段：只移动七个点里的两个，全部 21 个距离依然一模一样。',
      filmSwitchLangNote: '点击页面右上角切换语言，影片会自动切换中英文版本。',
      colClaim: '内容',
      colStatus: '状态',
      colScope: '如实界定',
      ledger: [
        ['四点同距、Z 关系和弦、三点特征盲区', '经典已知', 'Pauling & Shappell (1930)、Patterson (1939)、Forte (1973)、Childs (2006)、Callender & Hall (2007)、Radcliffe & Scott (1998)、Pozdnyakov 等 (2020)、Maffettone 等 (2024)。'],
        ['对一切大模数与素数成立的 Pell 开关族', '内部已证', '给出对所有大模数及素数一致成立的 Ω(n^0.78644) 下界。适用范围宽于 Lemke 等人在 13^k 上的 n^0.8107，但指数略低。未经外部同行评审。'],
        ['直线上固定两次三角形计数区分每一层', '内部已证', '针对标准 Pell 构造族的计算机辅助证明，并延伸到足够大的圆。依赖精确坐标计数。'],
        ['第 23 层 4,194,304 种排列的两计数验证', '计算验证', 'Python 与 C++ 双引擎核对无误。素数最小圆上是否每一层都只需两次计数仍为开放问题。'],
      ],
      links: [
        ['完整复现指南', 'REPRODUCE.md'],
        ['42 等分圆上的第三种排列', 'results/2026-12-12-third-arrangement/explore.html'],
        ['128 选 1 交互解码器', 'results/2026-12-12-minimum-measurements/explore.html'],
        ['研究笔记与 Lean 引理', 'notes/'],
        ['GitHub 仓库', 'https://github.com/Hmbown/homometry-lab'],
      ],
      footerDisclosure: '数学探索、代码、核验与影片展示均有 AI 工具参与。书面证明经过内部对抗复核，尚未经过外部同行评审，我们不主张历史首创。',
      printTitle: '六根木棍，两种形状（同距实验室）',
      printInstr: '沿轮廓剪下下方六根纸条，摆放在 12 刻度钟面上，使每根木棍两端落在刻度上、六根共交于四个顶点。图形 A 用 0、1、4、6；图形 B 用 0、1、3、7。',
    },
  };

  function detectLang() {
    const params = new URLSearchParams(window.location.search);
    const q = params.get('lang');
    if (q === 'zh' || window.location.hash === '#zh') return 'zh';
    if (q === 'en' || window.location.hash === '#en') return 'en';
    const nav = (navigator.language || '').toLowerCase();
    return nav.startsWith('zh') ? 'zh' : 'en';
  }

  let lang = detectLang();
  const T = () => I18N[lang];
  const $ = (id) => document.getElementById(id);

  function svgEl(tag, attrs = {}, parent = null) {
    const node = document.createElementNS(SVG_NS, tag);
    for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
    if (parent) parent.appendChild(node);
    return node;
  }

  // Header scroll backdrop
  const header = $('site-header');
  function updateHeaderScroll() {
    header.classList.toggle('scrolled', window.scrollY > 12);
  }
  window.addEventListener('scroll', updateHeaderScroll, { passive: true });
  updateHeaderScroll();

  // =========================================================================
  // CHAMBER 1: SIX STICKS KINETIC BENCH + PRINT SHEET
  // =========================================================================
  const STICKS_C = { x: 320, y: 230, r: 192 };
  const stickPoint = (k, c = STICKS_C) => [
    c.x + c.r * Math.sin((TAU * k) / 12),
    c.y - c.r * Math.cos((TAU * k) / 12),
  ];
  const stickLen = (d, r = STICKS_C.r) => 2 * r * Math.sin((Math.PI * d) / 12);

  function stickMap(shape) {
    const m = {};
    for (const [u, v, d] of edges12(shape)) m[d] = [u, v];
    return m;
  }
  const MAP_A = stickMap(SHAPE_A);
  const MAP_B = stickMap(SHAPE_B);

  function poseForPair(i, j) {
    const [x1, y1] = stickPoint(i);
    const [x2, y2] = stickPoint(j);
    let ang = Math.atan2(y2 - y1, x2 - x1);
    ang = ((ang % Math.PI) + Math.PI) % Math.PI;
    return [(x1 + x2) / 2, (y1 + y2) / 2, ang];
  }

  function shelfPose(d) {
    return [STICKS_C.x, STICKS_C.y - 135 + 54 * (d - 1), 0];
  }

  const sticksSvg = $('sticks-svg');
  // Background ring & 12 clock ticks
  svgEl('circle', {
    cx: STICKS_C.x, cy: STICKS_C.y, r: STICKS_C.r,
    fill: 'none', stroke: 'rgba(182,214,224,0.2)', 'stroke-width': 1.8,
  }, sticksSvg);
  for (let k = 0; k < 12; k++) {
    const [x, y] = stickPoint(k);
    svgEl('circle', { cx: x, cy: y, r: 3.5, fill: 'rgba(182,214,224,0.34)' }, sticksSvg);
    const [lx, ly] = stickPoint(k, { x: STICKS_C.x, y: STICKS_C.y, r: STICKS_C.r + 24 });
    const txt = svgEl('text', {
      x: lx, y: ly + 5, 'text-anchor': 'middle',
      fill: '#7d9aa7', 'font-size': 14, 'font-weight': 500,
    }, sticksSvg);
    txt.textContent = String(k);
  }

  // Ghost group for Overlay comparison
  const ghostGroup = svgEl('g', { opacity: 0 }, sticksSvg);
  for (let d = 1; d <= 6; d++) {
    const [u, v] = MAP_A[d];
    const [x1, y1] = stickPoint(u);
    const [x2, y2] = stickPoint(v);
    svgEl('line', {
      x1, y1, x2, y2,
      stroke: STICK_COLORS[d], 'stroke-width': 3.5, 'stroke-dasharray': '6 6',
      'stroke-linecap': 'round', opacity: 0.45,
    }, ghostGroup);
  }
  for (const k of SHAPE_A) {
    const [x, y] = stickPoint(k);
    svgEl('circle', { cx: x, cy: y, r: 7, fill: 'none', stroke: '#ff8e72', 'stroke-width': 2 }, ghostGroup);
  }

  const stickLines = [];
  for (let d = 1; d <= 6; d++) {
    const line = svgEl('line', {
      stroke: STICK_COLORS[d], 'stroke-width': 8.5, 'stroke-linecap': 'round',
      style: 'cursor:pointer',
    }, sticksSvg);
    line.addEventListener('mouseenter', () => highlightStick(d));
    line.addEventListener('mouseleave', () => highlightStick(0));
    line.addEventListener('click', () => highlightStick(activeStick === d ? 0 : d));
    stickLines[d] = line;
  }

  const stickDots = [];
  for (let i = 0; i < 4; i++) {
    stickDots.push(svgEl('circle', { r: 10.5, fill: '#f7f3e6', stroke: '#07131b', 'stroke-width': 2.5 }, sticksSvg));
  }

  let stickState = 'a';
  let activeStick = 0;
  let stickNow = {};
  let stickAnimId = 0;
  for (let d = 1; d <= 6; d++) stickNow[d] = poseForPair(...MAP_A[d]);

  function placeStick(d, pose) {
    stickNow[d] = pose;
    const half = stickLen(d) / 2;
    const dx = Math.cos(pose[2]) * half;
    const dy = Math.sin(pose[2]) * half;
    const line = stickLines[d];
    line.setAttribute('x1', pose[0] - dx);
    line.setAttribute('y1', pose[1] - dy);
    line.setAttribute('x2', pose[0] + dx);
    line.setAttribute('y2', pose[1] + dy);
  }

  function targetStickPose(state, d) {
    if (state === 'apart') return shelfPose(d);
    const map = state === 'a' ? MAP_A : MAP_B;
    return poseForPair(...map[d]);
  }

  function updateStickOpacity() {
    for (let d = 1; d <= 6; d++) {
      const dim = activeStick !== 0 && activeStick !== d;
      stickLines[d].setAttribute('opacity', dim ? '0.18' : '1');
      stickLines[d].setAttribute('stroke-width', activeStick === d ? '11.5' : '8.5');
    }
    const rows = $('sticks-rows').querySelectorAll('tr');
    rows.forEach((tr, idx) => tr.classList.toggle('active', activeStick === idx + 1));
    updateSticksCaption();
  }

  function highlightStick(d) {
    activeStick = d;
    updateStickOpacity();
  }

  function updateSticksCaption() {
    if (activeStick) {
      $('sticks-say').textContent = T().sayStickTrace(activeStick, MAP_A[activeStick], MAP_B[activeStick]);
      return;
    }
    const key = stickState === 'a' ? 'sayA' : stickState === 'apart' ? 'sayApart' : stickState === 'b' ? 'sayB' : 'sayOverlay';
    $('sticks-say').textContent = T()[key];
  }

  const smoothstep = (t) => t * t * (3 - 2 * t);

  function setStickState(next, withSound = true) {
    stickState = next;
    stickAnimId += 1;
    const runId = stickAnimId;

    $('sticks-mode').querySelectorAll('button').forEach((btn) => {
      btn.setAttribute('aria-pressed', String(btn.dataset.state === next));
    });

    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const from = {};
    for (let d = 1; d <= 6; d++) from[d] = [...stickNow[d]];
    const t0 = performance.now();

    ghostGroup.setAttribute('opacity', next === 'overlay' ? '1' : '0');
    stickDots.forEach((dot) => dot.setAttribute('opacity', '0'));
    updateSticksCaption();

    if (withSound) {
      for (let d = 1; d <= 6; d++) {
        window.HomometryAudio.woodClick(d, (d - 1) * 0.055, 0.14);
      }
    }

    function tick(now) {
      if (runId !== stickAnimId) return;
      let done = true;
      for (let d = 1; d <= 6; d++) {
        const u = reduced ? 1 : Math.min(1, Math.max(0, (now - t0 - 48 * (d - 1)) / 560));
        if (u < 1) done = false;
        const p = from[d];
        const q = targetStickPose(next, d);
        let turn = (((q[2] - p[2] + Math.PI / 2) % Math.PI) + Math.PI) % Math.PI - Math.PI / 2;
        const e = smoothstep(u);
        placeStick(d, [
          p[0] + (q[0] - p[0]) * e,
          p[1] + (q[1] - p[1]) * e,
          p[2] + turn * e,
        ]);
      }
      if (!done) {
        requestAnimationFrame(tick);
        return;
      }
      for (let d = 1; d <= 6; d++) placeStick(d, targetStickPose(next, d));
      if (next !== 'apart') {
        const corners = next === 'a' ? SHAPE_A : SHAPE_B;
        corners.forEach((k, idx) => {
          const [x, y] = stickPoint(k);
          stickDots[idx].setAttribute('cx', x);
          stickDots[idx].setAttribute('cy', y);
          stickDots[idx].setAttribute('opacity', '1');
        });
      }
      updateStickOpacity();
    }
    requestAnimationFrame(tick);
  }

  function renderStickTable() {
    const tbody = $('sticks-rows');
    tbody.innerHTML = '';
    for (let d = 1; d <= 6; d++) {
      const tr = document.createElement('tr');
      const w = Math.round(16 + d * 8.5);
      tr.innerHTML =
        `<td><span class="stick-swatch" style="width:${w}px;background:${STICK_COLORS[d]}"></span></td>` +
        `<td class="num">${d}</td>` +
        `<td class="num">${MAP_A[d][0]}, ${MAP_A[d][1]}</td>` +
        `<td class="num">${MAP_B[d][0]}, ${MAP_B[d][1]}</td>`;
      tr.addEventListener('mouseenter', () => highlightStick(d));
      tr.addEventListener('mouseleave', () => highlightStick(0));
      tr.addEventListener('click', () => highlightStick(activeStick === d ? 0 : d));
      tbody.appendChild(tr);
    }
  }

  $('sticks-mode').addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-state]');
    if (!btn) return;
    activeStick = 0;
    setStickState(btn.dataset.state, true);
  });

  $('sticks-play-both').addEventListener('click', () => {
    window.HomometryAudio.stopAll();
    setStickState('a', false);
    window.HomometryAudio.playChord(SHAPE_A, { arpeggiate: true, step: 0.2, sustain: 1.45, velocity: 0.23 });
    setTimeout(() => {
      setStickState('b', false);
      window.HomometryAudio.playChord(SHAPE_B, { arpeggiate: true, step: 0.2, sustain: 1.9, velocity: 0.23 });
    }, 2400);
  });

  $('print-btn').addEventListener('click', () => window.print());

  function buildPrintSheet() {
    const svg = $('print-svg');
    svg.innerHTML = '';
    const R = 58;
    const P = { x: 90, y: 66, r: R };
    svgEl('circle', { cx: P.x, cy: P.y, r: R, fill: 'none', stroke: '#000', 'stroke-width': 0.35 }, svg);
    for (let k = 0; k < 12; k++) {
      const [x, y] = stickPoint(k, P);
      svgEl('circle', { cx: x, cy: y, r: 1.2, fill: '#000' }, svg);
      const [lx, ly] = stickPoint(k, { x: P.x, y: P.y, r: R + 6.5 });
      const t = svgEl('text', {
        x: lx, y: ly + 1.5, 'text-anchor': 'middle', 'font-size': 4.2, fill: '#000',
      }, svg);
      t.textContent = `${k} (${NOTE_NAMES[k]})`;
    }
    for (let d = 1; d <= 6; d++) {
      const L = stickLen(d, R);
      const y = 140 + 17 * (d - 1);
      svgEl('rect', {
        x: 90 - L / 2 - 3.5, y: y - 4.2, width: L + 7, height: 8.4, rx: 4.2,
        fill: 'none', stroke: '#000', 'stroke-width': 0.35,
      }, svg);
      for (const s of [-1, 1]) {
        svgEl('circle', { cx: 90 + s * (L / 2), cy: y, r: 0.9, fill: '#000' }, svg);
      }
      const lbl = svgEl('text', { x: 90, y: y + 1.5, 'text-anchor': 'middle', 'font-size': 3.8, fill: '#000' }, svg);
      lbl.textContent = String(d);
    }
  }

  // =========================================================================
  // CHAMBER 2: EAR VS. X-RAY UNIFIED INSTRUMENT
  // =========================================================================
  let instRow = [...SHAPE_A];
  let instPending = null;
  let audioMode = 'piano';
  let rhythmTimer = null;
  let rhythmStep = -1;
  let playbackTimers = [];

  const clockBox = $('clock-box');
  const siteButtons = [];
  for (let i = 0; i < 12; i++) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'site-btn';
    const angle = (TAU * i) / 12;
    btn.style.left = `${50 + (146 / 360) * 100 * Math.sin(angle)}%`;
    btn.style.top = `${50 - (146 / 360) * 100 * Math.cos(angle)}%`;
    btn.innerHTML = `${NOTE_NAMES[i]}<span class="idx num">${i}</span>`;
    btn.setAttribute('aria-label', `${NOTE_NAMES[i]}, site ${i}`);
    btn.addEventListener('click', () => onClockSiteClick(i));
    clockBox.appendChild(btn);
    siteButtons.push(btn);
  }

  // Build synced 1-octave piano keyboard (C through B)
  const WHITE_PCS = [0, 2, 4, 5, 7, 9, 11];
  const BLACK_PCS = [
    { pc: 1, left: (1 / 7) * 100 },
    { pc: 3, left: (2 / 7) * 100 },
    { pc: 6, left: (4 / 7) * 100 },
    { pc: 8, left: (5 / 7) * 100 },
    { pc: 10, left: (6 / 7) * 100 },
  ];
  const pianoKeyEls = {};
  const pianoContainer = $('piano-keys');
  WHITE_PCS.forEach((pc) => {
    const k = document.createElement('button');
    k.type = 'button';
    k.className = 'piano-white';
    k.textContent = NOTE_NAMES[pc];
    k.addEventListener('click', () => {
      window.HomometryAudio.pianoNote(60 + pc, 0.01, 1.4, 0.25);
      flashNotes([pc], 360);
    });
    pianoContainer.appendChild(k);
    pianoKeyEls[pc] = k;
  });
  BLACK_PCS.forEach(({ pc, left }) => {
    const k = document.createElement('button');
    k.type = 'button';
    k.className = 'piano-black';
    k.style.left = `${left}%`;
    k.textContent = NOTE_NAMES[pc];
    k.addEventListener('click', () => {
      window.HomometryAudio.pianoNote(60 + pc, 0.01, 1.4, 0.25);
      flashNotes([pc], 360);
    });
    pianoContainer.appendChild(k);
    pianoKeyEls[pc] = k;
  });

  function clearPlaybackTimers() {
    playbackTimers.forEach(clearTimeout);
    playbackTimers = [];
    siteButtons.forEach((b) => b.classList.remove('lit'));
    Object.values(pianoKeyEls).forEach((k) => k.classList.remove('lit'));
  }

  function flashNotes(pcs, ms = 0) {
    siteButtons.forEach((b, i) => b.classList.toggle('lit', pcs.includes(i)));
    Object.entries(pianoKeyEls).forEach(([pc, el]) => el.classList.toggle('lit', pcs.includes(Number(pc))));
    if (ms > 0) {
      playbackTimers.push(setTimeout(() => flashNotes([]), ms));
    }
  }

  function stopRhythm() {
    if (rhythmTimer !== null) {
      clearInterval(rhythmTimer);
      rhythmTimer = null;
    }
    rhythmStep = -1;
    $('clock-hand').setAttribute('opacity', '0');
    $('clock-hub').setAttribute('opacity', '0');
    updatePlayButtonLabel();
    renderCrystalStrip();
  }

  function startRhythm() {
    stopRhythm();
    clearPlaybackTimers();
    const isB = dihedralOrbit(instRow, 12) === ORBIT_B;
    $('clock-hand').setAttribute('opacity', '1');
    $('clock-hub').setAttribute('opacity', '1');
    const stepMs = 230;
    const advance = () => {
      rhythmStep = (rhythmStep + 1) % 12;
      const angle = (TAU * rhythmStep) / 12;
      $('clock-hand').setAttribute('x2', String(180 + 132 * Math.sin(angle)));
      $('clock-hand').setAttribute('y2', String(180 - 132 * Math.cos(angle)));
      const hit = instRow.includes(rhythmStep);
      if (hit) {
        window.HomometryAudio.drumHit(rhythmStep === instRow[0], isB);
        flashNotes([rhythmStep], 170);
      } else {
        window.HomometryAudio.tickPulse();
      }
      renderCrystalStrip();
    };
    advance();
    rhythmTimer = setInterval(advance, stepMs);
    updatePlayButtonLabel();
  }

  function updatePlayButtonLabel() {
    const btn = $('play-current');
    if (audioMode === 'rhythm') {
      btn.textContent = rhythmTimer !== null ? T().stopRhythm : T().playRhythm;
    } else {
      btn.textContent = T().playChord;
    }
  }

  function onClockSiteClick(i) {
    if (instRow.includes(i)) {
      instPending = instPending === i ? null : i;
      window.HomometryAudio.pianoNote(60 + i, 0.01, 0.8, 0.2);
      renderInstrument();
      return;
    }
    if (instPending === null) {
      $('edit-hint').textContent = T().editIdle;
      return;
    }
    const prevOrbit = dihedralOrbit(instRow, 12);
    instRow = instRow.map((v) => (v === instPending ? i : v)).sort((a, b) => a - b);
    instPending = null;
    window.HomometryAudio.pianoNote(60 + i, 0.01, 1.0, 0.22);
    renderInstrument();

    // Celebrate if visitor forged a non-A homometric twin by hand
    const nextOrbit = dihedralOrbit(instRow, 12);
    if (nextOrbit === ORBIT_B && prevOrbit !== ORBIT_B) {
      const tris = minorTriads(instRow);
      if (tris.length) window.HomometryAudio.chime(tris[0].map((pc) => 60 + pc));
    }
  }

  function renderCrystalStrip() {
    const strip = $('crystal-strip');
    let html = '';
    for (let i = 0; i < 24; i++) {
      const mod = i % 12;
      const occupied = instRow.includes(mod);
      const beat = rhythmStep === mod;
      const cls = `strip-dot${occupied ? ' atom' : ''}${i >= 12 ? ' second-copy' : ''}${beat ? ' beat' : ''}`;
      html += `<span class="strip-cell"><i class="${cls}"></i></span>`;
    }
    strip.innerHTML = html;
  }

  function renderWaveAtPeak6(activeColor) {
    const [re, im] = complexAmplitude(instRow, 6);
    const reClean = Math.round(re * 100) / 100;
    const intensity = Math.round((re * re + im * im) * 10) / 10;
    $('peak6-val').textContent = T().peak6Readout(reClean, intensity);

    const svg = $('wave-svg');
    const midY = 32;
    const scaleY = 7.2;
    let dSum = '';
    for (let x = 0; x <= 360; x += 4) {
      const phase = (x / 360) * TAU * 3;
      const y = midY - (re * Math.cos(phase) - im * Math.sin(phase)) * scaleY;
      dSum += (x === 0 ? 'M' : 'L') + x + ' ' + y.toFixed(1);
    }
    svg.innerHTML =
      `<line x1="0" y1="${midY}" x2="360" y2="${midY}" stroke="rgba(182,214,224,0.22)" stroke-width="1"/>` +
      `<path d="${dSum}" fill="none" stroke="${activeColor}" stroke-width="2.6" stroke-linecap="round"/>`;
  }

  function renderInstrument() {
    const orbit = dihedralOrbit(instRow, 12);
    const isA = orbit === ORBIT_A;
    const isB = orbit === ORBIT_B;
    const exactA = instRow.join(',') === SHAPE_A.join(',');
    const exactB = instRow.join(',') === SHAPE_B.join(',');
    const color = isA ? '#ff8e72' : isB ? '#6be8cb' : '#f7f3e6';
    $('instrument-bench').style.setProperty('--active-color', color);
    $('peaks-chart').style.setProperty('--active-color', color);

    $('preset-bar').querySelectorAll('button').forEach((btn) => {
      btn.setAttribute('aria-pressed', String((btn.dataset.preset === 'a' && exactA) || (btn.dataset.preset === 'b' && exactB)));
    });

    siteButtons.forEach((b, i) => {
      b.setAttribute('aria-pressed', String(instRow.includes(i)));
      b.classList.toggle('pending', instPending === i);
    });
    Object.entries(pianoKeyEls).forEach(([pc, el]) => {
      el.classList.toggle('occupied', instRow.includes(Number(pc)));
    });

    $('edit-hint').textContent = instPending === null ? T().editIdle : T().editPending(NOTE_NAMES[instPending]);
    renderCrystalStrip();

    // Draw 3, 4, 5 step edges and triangle fill on clock
    const e = edges12(instRow);
    const tris = minorTriads(instRow);
    const pt12 = (k) => [180 + 146 * Math.sin((TAU * k) / 12), 180 - 146 * Math.cos((TAU * k) / 12)];
    let edgeSvg = '';
    if (tris.length) {
      const polyPts = tris[0].map((k) => pt12(k).join(',')).join(' ');
      edgeSvg += `<polygon points="${polyPts}" fill="rgba(246,207,101,0.18)" stroke="none"/>`;
    }
    for (const [u, v, d] of e) {
      if (d < 3 || d > 5) continue;
      const [x1, y1] = pt12(u);
      const [x2, y2] = pt12(v);
      const inTri = tris.some((t) => t.includes(u) && t.includes(v));
      edgeSvg += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${inTri ? '#f6cf65' : 'rgba(182,214,224,0.45)'}" stroke-width="${inTri ? 3.2 : 2.2}"/>`;
    }
    $('clock-edges').innerHTML = edgeSvg;

    // Diffraction peaks & glowing detector spots
    const peaks = diffractionPeaks(instRow);
    const matches = peaks.filter(([a, b], i) => a === TARGET_PEAKS[i][0] && b === TARGET_PEAKS[i][1]).length;
    $('diff-score').textContent = T().diffScore(matches);
    $('diff-score').style.color = matches === 11 ? '#6be8cb' : '#f6cf65';

    const vals = peaks.map(([a, b]) => Math.max(0, a + b * Math.sqrt(3)));
    const scale = Math.max(5.5, ...vals) * 1.08;

    $('detector-spots').innerHTML = vals.map((v, idx) => {
      const size = Math.round(8 + Math.sqrt(v) * 11);
      return `<div class="detector-spot-cell"><i class="detector-spot" style="width:${size}px;height:${size}px;opacity:${Math.min(1, 0.25 + v / 5)}" title="Order ${idx + 1}: ${v.toFixed(1)}"></i></div>`;
    }).join('');

    $('peaks-chart').innerHTML = vals.map((v, idx) => {
      const hPct = (100 * v) / scale;
      const tPct = (100 * TARGET_PEAKS[idx][0]) / scale;
      return (
        `<div class="peak-col">` +
        `<span class="peak-val num">${Number(v.toFixed(1))}</span>` +
        `<div class="peak-stem"><i class="peak-bar" style="height:${hPct}%"></i><b class="peak-target" style="bottom:${tPct}%"></b></div>` +
        `<span class="num">${idx + 1}</span></div>`
      );
    }).join('');

    $('diff-explain').textContent = matches === 11 ? (isA ? T().diffMatchA : T().diffMatchB) : T().diffMiss;
    renderWaveAtPeak6(color);

    // Triad & forge status
    $('lift-db').style.visibility = tris.length ? 'visible' : 'hidden';
    if (tris.length) {
      $('triad-status').textContent = T().triadFound(tris.map((t) => t.map((k) => NOTE_NAMES[k]).join(' ')).join(' / '));
      $('triad-explain').textContent = exactB ? T().triadExplainB : T().triadExplainFound;
    } else {
      $('triad-status').textContent = T().triadNone;
      $('triad-explain').textContent = exactA ? T().triadExplainA : T().triadExplainNone;
    }

    $('forge-banner').textContent = matches === 11 ? (isB ? T().forgeFound : T().forgeA) : T().forgePrompt;
    updatePlayButtonLabel();
  }

  $('preset-bar').addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-preset]');
    if (!btn) return;
    stopRhythm();
    clearPlaybackTimers();
    instPending = null;
    instRow = btn.dataset.preset === 'a' ? [...SHAPE_A] : [...SHAPE_B];
    renderInstrument();
  });

  $('audio-mode').addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-mode]');
    if (!btn) return;
    audioMode = btn.dataset.mode;
    $('audio-mode').querySelectorAll('button').forEach((b) => {
      b.setAttribute('aria-pressed', String(b.dataset.mode === audioMode));
    });
    if (audioMode === 'piano') stopRhythm();
    updatePlayButtonLabel();
  });

  $('play-current').addEventListener('click', () => {
    if (audioMode === 'rhythm') {
      if (rhythmTimer !== null) stopRhythm();
      else startRhythm();
      return;
    }
    clearPlaybackTimers();
    window.HomometryAudio.stopAll();
    playbackTimers = window.HomometryAudio.playChord(instRow, {
      arpeggiate: true, step: 0.24, sustain: 2.0, velocity: 0.24,
      onNote: (pcs) => flashNotes(pcs),
    });
  });

  $('lift-db').addEventListener('click', () => {
    const tris = minorTriads(instRow);
    if (!tris.length) return;
    stopRhythm();
    clearPlaybackTimers();
    window.HomometryAudio.stopAll();
    const tri = tris[0];
    // First play full chord, then fade into the isolated triad alone
    playbackTimers = window.HomometryAudio.playChord(instRow, {
      arpeggiate: false, sustain: 1.05, velocity: 0.21,
      onNote: (pcs) => flashNotes(pcs),
    });
    playbackTimers.push(setTimeout(() => {
      window.HomometryAudio.playChord(tri, {
        arpeggiate: true, step: 0.22, sustain: 2.1, velocity: 0.26,
        onNote: (pcs) => flashNotes(pcs),
      });
    }, 1050));
  });

  // =========================================================================
  // CHAMBER 4: PELL SWITCH BENCH + FOUR 47-STEP CIRCLES
  // =========================================================================
  let swBits = 1;
  let swWord = 1;
  let swGap = 1;

  function setupSwitches() {
    const depthSel = $('switch-depth');
    depthSel.innerHTML = '';
    [1, 2, 3, 4].forEach((b) => {
      const count = support(b, 0).length;
      const opt = new Option(`${count}`, String(b), false, b === swBits);
      depthSel.appendChild(opt);
    });

    const swWrap = $('switch-buttons');
    swWrap.innerHTML = '';
    for (let i = 0; i < swBits; i++) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.setAttribute('role', 'switch');
      btn.setAttribute('aria-checked', String(Boolean(swWord & (1 << i))));
      btn.textContent = T().switchLabel(i + 1);
      btn.addEventListener('click', () => {
        swWord ^= 1 << i;
        window.HomometryAudio.woodClick(i + 2, 0, 0.14);
        paintSwitches();
      });
      swWrap.appendChild(btn);
    }

    const allGaps = [...pairs(support(swBits, 0)).keys()].sort((a, b) => a - b);
    if (!allGaps.includes(swGap)) swGap = allGaps[0];
    const gapStrip = $('gap-strip');
    gapStrip.innerHTML = '';
    // Keep gap buttons tidy on larger sizes by showing up to 24 evenly sampled + small gaps
    const shown = allGaps.length <= 28 ? allGaps : [
      ...allGaps.slice(0, 14),
      ...allGaps.filter((_, idx) => idx >= 14 && idx % Math.ceil((allGaps.length - 14) / 14) === 0),
      allGaps[allGaps.length - 1],
    ];
    const uniqueShown = [...new Set(shown)].sort((a, b) => a - b);
    if (!uniqueShown.includes(swGap)) swGap = uniqueShown[0];

    uniqueShown.forEach((d) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'gap-chip num';
      btn.textContent = String(d);
      btn.dataset.gap = String(d);
      btn.addEventListener('click', () => {
        swGap = d;
        paintSwitches();
      });
      gapStrip.appendChild(btn);
    });

    paintSwitches();
  }

  function paintSwitches() {
    const rows = [support(swBits, 0), support(swBits, swWord)];
    const tables = rows.map(pairs);
    const [ta, tb] = tables;
    if (ta.size !== tb.size || [...ta].some(([d, v]) => tb.get(d)?.length !== v.length)) {
      throw Error('Unequal distance lists');
    }

    [...$('switch-buttons').children].forEach((b, i) => {
      b.setAttribute('aria-checked', String(Boolean(swWord & (1 << i))));
    });
    $('gap-strip').querySelectorAll('button').forEach((b) => {
      b.setAttribute('aria-pressed', String(Number(b.dataset.gap) === swGap));
    });

    const n = rows[0].length;
    const totalPairs = (n * (n - 1)) / 2;
    const totalArr = 1 << swBits;
    const matches = ta.get(swGap).length;

    const svg = $('switch-svg');
    const W = 940;
    const span = rows[0][rows[0].length - 1];
    const xPos = (p) => 22 + ((W - 44) * p) / span;
    const rDot = Math.max(3.6, Math.min(9.5, ((W - 44) / span) * 0.36));

    let markup = '';
    rows.forEach((row, j) => {
      const y = 104 + j * 144;
      const col = j ? '#6be8cb' : '#ff8e72';
      const rowSet = new Set(row);
      const otherSet = new Set(rows[1 - j]);
      markup += `<text x="18" y="${y - 74}" fill="${col}" font-size="16" font-weight="600">${j ? T().yourRow : T().origRow}</text>`;
      markup += `<line x1="22" y1="${y}" x2="${W - 22}" y2="${y}" stroke="rgba(182,214,224,0.28)" stroke-width="2"/>`;

      const arcList = tables[j].get(swGap);
      for (const [l, h] of arcList) {
        const lift = Math.min(82, 22 + (swGap * (W - 44)) / span * 0.36);
        markup += `<path d="M${xPos(l)} ${y} Q${xPos((l + h) / 2)} ${y - lift} ${xPos(h)} ${y}" fill="none" stroke="#f6cf65" stroke-width="${arcList.length > 18 ? 1.5 : 2.5}" opacity="${arcList.length > 18 ? 0.65 : 0.92}"/>`;
      }

      if (span <= 60) {
        for (let p = 0; p <= span; p++) {
          const active = rowSet.has(p);
          const fill = active ? (otherSet.has(p) ? '#f7f3e6' : col) : 'rgba(182,214,224,0.25)';
          markup += `<circle cx="${xPos(p)}" cy="${y}" r="${active ? rDot : Math.min(2.4, rDot * 0.32)}" fill="${fill}"/>`;
          if (swBits === 1 || (swBits === 2 && active)) {
            markup += `<text x="${xPos(p)}" y="${y + 28}" text-anchor="middle" fill="${active ? fill : '#6e8c99'}" font-size="14">${p}</text>`;
          }
        }
      } else {
        for (const p of row) {
          const fill = otherSet.has(p) ? '#f7f3e6' : col;
          markup += `<circle cx="${xPos(p)}" cy="${y}" r="${rDot}" fill="${fill}"/>`;
        }
      }
    });

    svg.innerHTML = markup;
    $('switch-status').textContent = T().swStatus(swWord + 1, totalArr, totalPairs, swWord === 0);
    $('switch-gap-note').textContent = T().swGapNote(swGap, matches);
  }

  $('switch-depth').addEventListener('change', (e) => {
    swBits = Number(e.target.value);
    swWord = 1;
    swGap = 1;
    setupSwitches();
  });

  // Four 47-step circles tie-breaker
  let c4Target = 2;
  let c4Clues = [];
  let c4Last = 0;
  const C4_LETTERS = ['A', 'B', 'C', 'D'];

  function c4CircleSvg(set, step) {
    const hits = step ? triples47(set, step) : [];
    const lit = new Set(hits.flat());
    const xy = (i, r = 84) => [100 + r * Math.sin((TAU * i) / 47), 100 - r * Math.cos((TAU * i) / 47)];

    let lines = '';
    for (const [a, b, c] of hits) {
      const [ax, ay] = xy(a);
      const [bx, by] = xy(b);
      const [cx, cy] = xy(c);
      const [mx, my] = xy(b, step === 2 ? 64 : 42);
      const stroke = step === 2 ? '#6be8cb' : '#f6cf65';
      lines += `<polyline points="${ax},${ay} ${bx},${by} ${cx},${cy}" fill="none" stroke="${stroke}" stroke-width="2.4"/>`;
      lines += `<path d="M${ax} ${ay} Q${mx} ${my} ${cx} ${cy}" fill="none" stroke="${stroke}" stroke-width="1.4" opacity="0.72"/>`;
    }

    const setLookup = new Set(set);
    let dots = '';
    for (let i = 0; i < 47; i++) {
      const [x, y] = xy(i);
      const isLit = lit.has(i);
      const occ = setLookup.has(i);
      const fill = isLit ? (step === 2 ? '#6be8cb' : '#f6cf65') : occ ? '#f7f3e6' : 'rgba(182,214,224,0.22)';
      dots += `<circle cx="${x}" cy="${y}" r="${isLit ? 4.6 : occ ? 3.8 : 1.5}" fill="${fill}"/>`;
    }
    return `<svg viewBox="0 0 200 200" role="img" aria-label="17 dots on 47 positions"><circle cx="100" cy="100" r="84" fill="none" stroke="rgba(182,214,224,0.18)"/>${lines}${dots}</svg>`;
  }

  function renderC4() {
    const ans = (step) => triples47(CIRCLES_47[c4Target], step).length;
    [2, 7].forEach((step) => {
      const btn = $(step === 2 ? 'c4-clue2' : 'c4-clue7');
      const on = c4Clues.includes(step);
      btn.setAttribute('aria-checked', String(on));
      btn.textContent = T().c4Clue(step, on, ans(step));
    });

    let remaining = 0;
    const board = $('c4-board');
    board.innerHTML = CIRCLES_47.map((s, idx) => {
      const pass = c4Clues.every((step) => triples47(s, step).length === ans(step));
      if (pass) remaining += 1;
      const solved = pass && c4Clues.length === 2;
      const stateLabel = solved ? T().c4StateHit : pass ? T().c4StatePoss : T().c4StateOut;
      const counts = c4Clues.map((step) => {
        const count = triples47(s, step).length;
        const ok = count === ans(step);
        return `<span class="${ok ? 'yes' : 'no'}">${step}: ${count}</span>`;
      }).join(' · ');
      return (
        `<article class="ring-slot ${solved ? 'hit' : pass ? '' : 'out'}">` +
        `<div class="ring-head"><span class="ring-letter">${C4_LETTERS[idx]}</span><span class="ring-state">${stateLabel}</span></div>` +
        c4CircleSvg(s, c4Last) +
        `<div class="ring-counts num">${counts || '17'}</div>` +
        `</article>`
      );
    }).join('');

    $('c4-left').textContent = remaining === 1 ? T().c4Solved(C4_LETTERS[c4Target]) : T().c4Left(remaining);
    $('c4-msg').textContent =
      c4Clues.length === 0 ? T().c4MsgStart :
      remaining === 1 ? T().c4MsgDone(C4_LETTERS[c4Target]) : T().c4MsgTwo;
  }

  [2, 7].forEach((step) => {
    $(step === 2 ? 'c4-clue2' : 'c4-clue7').addEventListener('click', () => {
      if (c4Clues.includes(step)) c4Clues = c4Clues.filter((x) => x !== step);
      else c4Clues.push(step);
      c4Last = c4Clues[c4Clues.length - 1] || 0;
      window.HomometryAudio.woodClick(step === 2 ? 4 : 2, 0, 0.12);
      renderC4();
      if (c4Clues.length === 2) window.HomometryAudio.chime([60, 64, 67]);
    });
  });

  $('c4-new').addEventListener('click', () => {
    c4Target = (c4Target + 1 + Math.floor(Math.random() * 3)) % 4;
    c4Clues = [];
    c4Last = 0;
    renderC4();
  });

  // =========================================================================
  // CHAMBER 5: WHEN EVERY TRIANGLE TIES (9 DOTS ON 18)
  // =========================================================================
  const DECK_A = triangles18ByShape(TIE_A);
  const DECK_B = triangles18ByShape(TIE_B);
  const ALL_27_SHAPES = [...DECK_A.keys()].sort((a, b) => {
    if (a === '6-6-6') return -1;
    if (b === '6-6-6') return 1;
    return cmpIntArr(a.split('-').map(Number), b.split('-').map(Number));
  });
  const RUNS_A = runs4In18(TIE_A);
  const RUNS_B = runs4In18(TIE_B);

  let tieOrder = 3;
  let tieShape = '6-6-6';

  function populateTieShapes() {
    const sel = $('tie-shape-select');
    sel.innerHTML = '';
    ALL_27_SHAPES.forEach((shape) => {
      const count = DECK_A.get(shape).length;
      sel.appendChild(new Option(T().tieShapeOption(shape, count), shape, false, shape === tieShape));
    });
  }

  function renderTieRing(svgId, row, accentColor) {
    const svg = $(svgId);
    const R = 132;
    const cx = 170, cy = 170;
    const pt = (i, r = R) => [cx + r * Math.sin((TAU * i) / TIE_N), cy - r * Math.cos((TAU * i) / TIE_N)];
    const rowSet = new Set(row);

    let html = `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="rgba(182,214,224,0.22)" stroke-width="2"/>`;

    const lit = new Set();
    if (tieOrder === 3) {
      const tris = (row === TIE_A ? DECK_A : DECK_B).get(tieShape) || [];
      tris.forEach((tri, idx) => {
        tri.forEach((v) => lit.add(v));
        const pts = tri.map((v) => pt(v).join(',')).join(' ');
        const stroke = idx % 2 === 0 ? '#6be8cb' : '#86b7ff';
        html += `<polygon points="${pts}" fill="${idx === 0 ? 'rgba(107,232,203,0.12)' : 'none'}" stroke="${stroke}" stroke-width="2.4" opacity="0.9"/>`;
      });
    } else {
      const runs = row === TIE_A ? RUNS_A : RUNS_B;
      runs.forEach((run, idx) => {
        run.forEach((v) => lit.add(v));
        const rArc = R + 12 + idx * 14;
        const [sx, sy] = pt(run[0], rArc);
        const [ex, ey] = pt(run[3], rArc);
        const col = idx === 0 ? '#f6cf65' : '#ff8e72';
        html += `<path d="M ${sx} ${sy} A ${rArc} ${rArc} 0 0 1 ${ex} ${ey}" fill="none" stroke="${col}" stroke-width="4.5" stroke-linecap="round"/>`;
      });
    }

    for (let i = 0; i < TIE_N; i++) {
      const [x, y] = pt(i);
      const occ = rowSet.has(i);
      const isLit = lit.has(i);
      const fill = occ ? (isLit ? accentColor : '#f7f3e6') : 'rgba(182,214,224,0.28)';
      html += `<circle cx="${x}" cy="${y}" r="${occ ? (isLit ? 9.5 : 8) : 2.6}" fill="${fill}" stroke="${occ ? '#07131b' : 'none'}" stroke-width="2"/>`;
      const [lx, ly] = pt(i, R - 20);
      if (occ) {
        html += `<text x="${lx}" y="${ly + 4}" text-anchor="middle" fill="#8faab7" font-size="11">${i}</text>`;
      }
    }
    svg.innerHTML = html;
  }

  function renderTieChamber() {
    $('tie-mode').querySelectorAll('button').forEach((btn) => {
      btn.setAttribute('aria-pressed', String(Number(btn.dataset.order) === tieOrder));
    });
    $('tie-shape-wrap').style.display = tieOrder === 3 ? 'flex' : 'none';

    renderTieRing('tie-svg-a', TIE_A, tieOrder === 3 ? '#6be8cb' : '#ff8e72');
    renderTieRing('tie-svg-b', TIE_B, tieOrder === 3 ? '#6be8cb' : '#f6cf65');

    const countA = $('tie-count-a');
    const countB = $('tie-count-b');
    countA.className = 'tie-count-readout' + (tieOrder === 4 ? ' split-left' : '');
    countB.className = 'tie-count-readout' + (tieOrder === 4 ? ' split-right' : '');

    if (tieOrder === 3) {
      const nA = DECK_A.get(tieShape).length;
      const nB = DECK_B.get(tieShape).length;
      countA.textContent = T().tieCountTri(nA);
      countB.textContent = T().tieCountTri(nB);
      $('tie-verdict-text').textContent = T().tieVerdict3(tieShape, nA);
      $('tie-break-btn').textContent = T().tieBreakBtn;
    } else {
      countA.textContent = T().tieCountRun(RUNS_A.length);
      countB.textContent = T().tieCountRun(RUNS_B.length);
      $('tie-verdict-text').textContent = T().tieVerdict4;
      $('tie-break-btn').textContent = T().tieBackBtn;
    }
  }

  $('tie-mode').addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-order]');
    if (!btn) return;
    tieOrder = Number(btn.dataset.order);
    if (tieOrder === 4) window.HomometryAudio.chime([60, 63, 67]);
    renderTieChamber();
  });

  $('tie-shape-select').addEventListener('change', (e) => {
    tieShape = e.target.value;
    window.HomometryAudio.woodClick(3, 0, 0.1);
    renderTieChamber();
  });

  $('tie-break-btn').addEventListener('click', () => {
    tieOrder = tieOrder === 3 ? 4 : 3;
    if (tieOrder === 4) window.HomometryAudio.chime([60, 63, 67]);
    renderTieChamber();
  });

  // =========================================================================
  // CHAMBER 6: FILM PLAYER & HONEST RESEARCH LEDGER
  // =========================================================================
  let currentClip = 'full';

  function updateFilmPlayer() {
    const video = $('film-player');
    const file = currentClip === 'full' ? `films/homometry-${lang}-1080.mp4` : `films/switch-${lang}.mp4`;
    const poster = `assets/poster-${lang}.jpg`;
    if (video.getAttribute('poster') !== poster) {
      video.setAttribute('poster', poster);
    }
    if (video.getAttribute('src') !== file) {
      video.pause();
      video.setAttribute('src', file);
    }
    $('film-picker').querySelectorAll('button').forEach((b) => {
      b.setAttribute('aria-pressed', String(b.dataset.clip === currentClip));
    });
    $('film-desc').textContent = currentClip === 'full' ? T().filmDescFull : T().filmDescSwitch;
  }

  $('film-picker').addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-clip]');
    if (!btn) return;
    currentClip = btn.dataset.clip;
    updateFilmPlayer();
  });

  function renderLedgerAndLinks() {
    const tbody = $('ledger-body');
    tbody.innerHTML = T().ledger.map(([claim, status, scope]) =>
      `<tr><td>${claim}</td><td class="status-cell">${status}</td><td>${scope}</td></tr>`
    ).join('');

    const links = $('deep-links');
    links.innerHTML = T().links.map(([label, href]) => {
      const ext = href.startsWith('http') ? ' target="_blank" rel="noopener"' : '';
      return `<a href="${href}"${ext}>${label}</a>`;
    }).join('');
  }

  // =========================================================================
  // GLOBAL LANGUAGE & MUTE CONTROLS
  // =========================================================================
  function applyLanguage() {
    document.documentElement.lang = lang === 'zh' ? 'zh-Hans' : 'en';
    document.title = T().pageTitle;
    $('lang-btn').textContent = T().langSwitch;
    $('lang-btn').lang = lang === 'zh' ? 'en' : 'zh-Hans';

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.dataset.i18n;
      if (typeof T()[key] === 'string') el.textContent = T()[key];
    });

    $('mute-btn').textContent = window.HomometryAudio.isMuted() ? T().soundOff : T().soundOn;
    $('print-title').textContent = T().printTitle;
    $('print-instructions').textContent = T().printInstr;

    updateSticksCaption();
    renderInstrument();
    setupSwitches();
    renderC4();
    populateTieShapes();
    renderTieChamber();
    updateFilmPlayer();
    renderLedgerAndLinks();
  }

  $('lang-btn').addEventListener('click', () => {
    lang = lang === 'zh' ? 'en' : 'zh';
    history.replaceState(null, '', '#' + lang);
    applyLanguage();
  });

  $('mute-btn').addEventListener('click', () => {
    const nextMuted = !window.HomometryAudio.isMuted();
    window.HomometryAudio.setMuted(nextMuted);
    if (nextMuted) stopRhythm();
    $('mute-btn').setAttribute('aria-pressed', String(nextMuted));
    $('mute-btn').textContent = nextMuted ? T().soundOff : T().soundOn;
  });

  // Initial render
  renderStickTable();
  buildPrintSheet();
  for (let d = 1; d <= 6; d++) placeStick(d, poseForPair(...MAP_A[d]));
  setStickState('a', false);
  applyLanguage();
})();
