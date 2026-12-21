"""Concepts, file i: quality (Quality of speculation) terms that the Quality of Speculation chapter (data/src/quality.py) needs.
Written by the quality worker, 21 Dec 2026. See plan/quality-spec-2026-12-21.md and plan/reports/quality.md.
Terms already in the glossary (calibration, plausible-futures, perceptual-bridge, futures-cone, robust-decision, …) are referred to, not repeated."""
from _w import C, X

MURPHY = "Allan H. Murphy (1993), What is a good forecast? An essay on the nature of goodness in weather forecasting. Weather and Forecasting 8(2): 281–293. doi:10.1175/1520-0434(1993)008<0281:WIAGFA>2.0.CO;2"
GNEITING = "Tilmann Gneiting, Fadoua Balabdaoui & Adrian E. Raftery (2007), Probabilistic forecasts, calibration and sharpness. Journal of the Royal Statistical Society Series B 69(2): 243–268. doi:10.1111/j.1467-9868.2007.00587.x"
IPCC = "Michael D. Mastrandrea, Christopher B. Field, Thomas F. Stocker et al. (2010), Guidance Note for Lead Authors of the IPCC Fifth Assessment Report on Consistent Treatment of Uncertainties. Intergovernmental Panel on Climate Change."
CASH = "David W. Cash, William C. Clark, Frank Alcock, Nancy M. Dickson, Noelle Eckley, David H. Guston, Jill Jäger & Ronald B. Mitchell (2003), Knowledge systems for sustainable development. PNAS 100(14): 8086–8091. doi:10.1073/pnas.1231332100"
GRUNWALD = "Armin Grunwald (2013), Modes of orientation provided by futures studies: making sense of diversity and divergence. European Journal of Futures Research 2: 30. doi:10.1007/s40309-013-0030-5"
BRECHT = "Bertolt Brecht (1964), Brecht on Theatre: The Development of an Aesthetic, ed. and trans. John Willett. New York: Hill and Wang; London: Methuen."

CONCEPTS = [
 C('forecast-goodness', "Forecast goodness (consistency, quality, value)", "预测的好（一致性、质量、价值）", 'quality',
   "Allan Murphy's (1993) answer to 'what is a good forecast?': three distinct kinds of goodness. Consistency is the match between the forecaster's judgement and the forecast issued; quality is the match between forecasts and what is then observed; value is the benefit decision makers gain by using the forecasts. A forecast can be good in one sense and poor in another.",
   "Allan Murphy（1993）对“什么是好的预测”的回答：三种不同的“好”。一致性指预测者的判断与发出的预测是否相符；质量指预测与随后观测到的结果是否相符；价值指决策者使用预测所得到的收益。一个预测可能在一种意义上好、在另一种意义上差。",
   by="Allan H. Murphy", year=1993, cite=MURPHY, url="https://doi.org/10.1175/1520-0434(1993)008<0281:WIAGFA>2.0.CO;2",
   see=["calibration", "brier-score", "sharpness"], aka=["types of goodness"], aka_zh=["好预测的三种类型"]),
 C('brier-score', "Brier score", "布里尔分数", 'quality',
   "A score for probability forecasts of events that either happen or do not: the mean squared difference between the stated probability and the outcome (1 if it happened, 0 if not). Lower is better; 0 is perfect. Glenn Brier proposed it in 1950 for weather forecasts; forecasting tournaments such as Tetlock's Good Judgment Project use it to rank forecasters.",
   "一种为“发生或不发生”的事件的概率预测打分的方法：所给概率与结果（发生记 1，不发生记 0）之差的平方的平均值。分数越低越好，0 为完美。Glenn Brier 于 1950 年为天气预报提出它；Tetlock 的“良好判断计划”等预测竞赛用它给预测者排名。",
   by="Glenn W. Brier", year=1950, source="brier-1950-verification-forecasts-expressed-terms",
   see=["calibration", "forecast-goodness", "superforecasting"], aka=["Brier skill"], aka_zh=["Brier 分数"]),
 C('sharpness', "Sharpness", "锐度", 'quality',
   "How concentrated a probabilistic forecast is: a forecast that puts most of its probability on a narrow range is sharp, one that spreads it widely is vague. Sharpness is a property of the forecasts alone. Gneiting, Balabdaoui and Raftery (2007) state the goal of probabilistic forecasting as maximising sharpness subject to calibration: be as definite as the record of hits allows.",
   "概率预测有多集中：把大部分概率放在一个窄范围上的预测是“锐”的，把概率铺得很开的预测是含糊的。锐度只是预测本身的性质。Gneiting、Balabdaoui 与 Raftery（2007）把概率预测的目标表述为“在校准的前提下使锐度最大”：在命中记录允许的范围内尽量明确。",
   by="Tilmann Gneiting, Fadoua Balabdaoui, Adrian E. Raftery", year=2007, cite=GNEITING, url="https://doi.org/10.1111/j.1467-9868.2007.00587.x",
   vs=["calibration"], see=["brier-score", "forecast-goodness"]),
 C('calibrated-language', "Calibrated uncertainty language (IPCC)", "校准的不确定性语言（IPCC）", 'quality',
   "The IPCC's scheme for stating how certain a finding is. Confidence is a qualitative judgement from the type, amount, quality and consistency of evidence and the degree of agreement, given in five levels from 'very low' to 'very high'. Likelihood is a probability, given in fixed terms such as 'virtually certain' (99–100%), 'very likely' (90–100%) and 'likely' (66–100%).",
   "IPCC 用来说明一项结论有多确定的方案。“信度”是依据证据的类型、数量、质量与一致性以及共识程度作出的定性判断，分为从“很低”到“很高”五级。“可能性”是概率，用固定的词表达，如“几乎确定”（99–100%）、“很可能”（90–100%）、“可能”（66–100%）。",
   by="Michael D. Mastrandrea et al. (IPCC)", year=2010, cite=IPCC, url="https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf",
   see=["calibration", "uncertainty", "deep-uncertainty"], aka=["IPCC likelihood and confidence"], aka_zh=["IPCC 的可能性与信度"]),
 C('salience-credibility-legitimacy', "Salience, credibility, legitimacy", "显著性、可信性、正当性", 'quality',
   "Three conditions under which knowledge is used in decisions, set out by Cash, Clark and colleagues (2003): salience (relevant to the decision makers' needs), credibility (scientifically adequate) and legitimacy (produced by a process that respects stakeholders' values and is fair). They trade off against each other. The European Environment Agency's 2009 review of scenario evaluation applies the trio to scenarios.",
   "Cash、Clark 等人（2003）提出的知识能被用于决策的三个条件：显著性（与决策者的需要相关）、可信性（在科学上站得住）与正当性（产生过程公平、尊重利益相关者的价值）。三者之间相互牵制。欧洲环境署 2009 年关于情景评估的综述把这三者用于评判情景。",
   by="David W. Cash, William C. Clark et al.", year=2003, cite=CASH, url="https://doi.org/10.1073/pnas.1231332100",
   see=["extended-peer-community", "scenario"], aka=["SCL", "credibility, salience and legitimacy"], aka_zh=["可信、显著、正当"]),
 C('extended-peer-community', "Extended peer community", "扩展的同行共同体", 'quality',
   "Funtowicz and Ravetz's (1993) proposal for checking knowledge in 'post-normal' situations, where facts are uncertain, values in dispute, stakes high and decisions urgent. Since truth cannot settle such questions, the quality of the knowledge must be judged by everyone with a stake in the issue, not only by certified experts.",
   "Funtowicz 与 Ravetz（1993）为“后常态”情境提出的知识检验方式：在事实不确定、价值有争议、利害重大且决策紧迫的情况下，真理无法裁决问题，知识的质量就必须由所有与该议题利害相关的人来评判，而不只是由有资质的专家评判。",
   by="Silvio Funtowicz, Jerome Ravetz", year=1993, source="funtowicz-1993-science-post-normal-age",
   see=["postnormal-times", "salience-credibility-legitimacy", "participatory-speculative-design"], aka=["extended peer review"], aka_zh=["扩展同行评议"]),
 C('hermeneutic-orientation', "Hermeneutic orientation", "诠释学式的导向", 'quality',
   "Armin Grunwald's (2013) third mode in which futures can guide action. Mode 1 treats statements about the future as a reliable frame for decisions (prognosis); mode 2 uses a set of diverse scenarios to find robust strategies; when futures diverge as far as paradise and apocalypse, mode 3 reads them as a mirror of the present, to learn what we hope and fear today.",
   "Armin Grunwald（2013）提出的未来为行动提供导向的第三种模式。模式一把关于未来的陈述当作可靠的决策框架（预测）；模式二用一组多样的情景寻找稳健策略；当各种未来分歧到天堂与末日那样远时，模式三把它们当作当下的镜子来解读，从中了解我们今天希望什么、害怕什么。",
   by="Armin Grunwald", year=2013, cite=GRUNWALD, url="https://doi.org/10.1007/s40309-013-0030-5",
   see=["robust-decision", "vision", "sociotechnical-imaginary"], aka=["mode 3 orientation", "hermeneutic vision assessment"], aka_zh=["第三种导向模式", "诠释学式愿景评估"]),
 C('litany', "Litany (CLA)", "表层叙述（litany）", 'quality',
   "The top layer of Sohail Inayatullah's causal layered analysis: the official, quantitative, unquestioned view of an issue, as heard in headlines and trend reports. Below it lie systemic causes, worldview and myth or metaphor. A future that stays at the litany changes only the surface; CLA asks analysts to go down the layers and back up.",
   "Sohail Inayatullah 因果层次分析的最上层：对一个议题的官方的、量化的、不受质疑的看法，就像新闻标题和趋势报告里听到的那样。其下依次是系统原因、世界观与神话或隐喻。停留在表层叙述的未来只改变表面；CLA 要求分析者沿各层往下走，再走回上来。",
   by="Sohail Inayatullah", year=1998, source="inayatullah-1998-causal-layered-analysis-poststructuralism",
   see=["critical-futures", "used-future"], aka=["the litany"], aka_zh=["连祷层", "表层"]),
 C('verfremdungseffekt', "Distancing effect (Verfremdungseffekt)", "间离效果", 'quality',
   "Bertolt Brecht's theatre technique of keeping the audience from losing itself in the illusion, by showing the stage machinery, breaking scenes with songs and captions, and having actors present rather than become their characters, so that spectators judge what they see. It is the classic argument that immersion and critical reflection pull against each other.",
   "Bertolt Brecht 的戏剧手法：通过暴露舞台机关、用歌曲与字幕打断场景、让演员“呈现”而非“化身”角色，使观众不沉溺于幻觉，从而对所见之物作出判断。它是“沉浸与批判性反思彼此牵制”这一论点的经典来源。",
   by="Bertolt Brecht", year=1936, cite=BRECHT,
   see=["cognitive-estrangement", "experiential-futures", "immersive-speculative-enactment"], aka=["alienation effect", "V-effect", "estrangement effect"], aka_zh=["陌生化效果", "间离效应"]),
 C('narrative-transportation', "Narrative transportation", "叙事传输", 'quality',
   "Being carried into a story so fully that one's attention, imagery and feelings are absorbed by it. Melanie Green and Timothy Brock (2000) measured it and found that more transported readers held beliefs closer to the story's and found fewer false notes in it. It is one reason vivid futures persuade, whatever their evidence.",
   "被一个故事完全带进去，注意力、想象与情感都被它吸住。Melanie Green 与 Timothy Brock（2000）对它进行了测量，发现被传输得越深的读者，信念越接近故事所示，也越少挑出故事里的破绽。这是生动的未来不论证据如何都能说服人的原因之一。",
   by="Melanie C. Green, Timothy C. Brock", year=2000, source="green-2000-role-transportation-persuasiveness-public",
   see=["experiential-gulf", "suspension-of-disbelief"], aka=["transportation"], aka_zh=["叙事卷入"]),
 C('four-laws-of-futures-studies', "Sardar's four laws of futures studies", "Sardar 的未来研究四定律", 'quality',
   "Ziauddin Sardar's (2010) four defining features of futures studies: it is wicked (it deals largely with complex, interconnected problems), MAD (it emphasises mutually assured diversity), sceptical (it questions dominant axioms and assumptions) and futureless (it bears fruit largely in the present). They work as criteria for judging futures work.",
   "Ziauddin Sardar（2010）为未来研究提出的四个界定特征：它是“棘手的”（主要处理复杂、相互关联的问题）、“MAD”的（强调相互保证的多样性）、“怀疑的”（质疑占主导的公理与假设），以及“无未来的”（其成果主要结在当下）。它们可以用作评判未来研究工作的标准。",
   by="Ziauddin Sardar", year=2010, source="sardar-2010-namesake-futures-futures-studies",
   see=["plural-futures", "colonisation-of-the-future", "critical-futures"], aka=["wicked, MAD, sceptical, futureless"], aka_zh=["棘手、MAD、怀疑、无未来"]),
]

DISTINCTIONS = [
 X("x-forecast-scores", "Scoring a probability forecast", "如何给概率预测打分",
   ["calibration", "sharpness", "brier-score", "forecast-goodness"],
   "Forecasters use several words for what makes a probability forecast good. Calibration and sharpness are two properties; the Brier score folds them into one number; Murphy's three kinds of goodness put all of this under 'quality' and add consistency and value.",
   "预测者用好几个词来说一个概率预测好在哪里。校准与锐度是两种性质；Brier 分数把它们合成一个数字；Murphy 的三种“好”把这些都归入“质量”，并加上一致性与价值。",
   [("Question it answers", "回答什么问题", [
      ("Do things said to be 70% likely happen about 70% of the time?", "说有 70% 可能的事，是否大约七成发生了？"),
      ("How definite is the forecast?", "预测有多明确？"),
      ("How far were the stated probabilities from what happened?", "所给概率离实际结果有多远？"),
      ("Good in which sense: honest, accurate or useful?", "在哪种意义上好：诚实、准确还是有用？")]),
    ("Property of", "属于谁的性质", [
      ("Forecasts and outcomes together", "预测与结果的合并"),
      ("The forecasts alone", "仅预测本身"),
      ("Forecasts and outcomes together", "预测与结果的合并"),
      ("Forecaster, forecasts, outcomes and users", "预测者、预测、结果与使用者")]),
    ("Cheap way to look good", "取巧的办法", [
      ("Always give the base rate: calibrated but uninformative", "总是报出基础比率：校准良好却没有信息"),
      ("Be very confident: sharp but often wrong", "极其自信：很锐，却常出错"),
      ("Only answer easy questions", "只回答容易的问题"),
      ("None: the three can diverge, which is the point", "没有：三者可能背离，这正是要点")]),
    ("Who proposed it", "由谁提出", [
      ("Long used in meteorology; central to Tetlock's tournaments", "气象学中早已使用；是 Tetlock 预测竞赛的核心"),
      ("Gneiting, Balabdaoui & Raftery (2007) as a goal", "Gneiting、Balabdaoui 与 Raftery（2007）作为目标"),
      ("Glenn Brier (1950)", "气象学家 Glenn Brier（1950）"),
      ("Allan Murphy (1993)", "气象学家 Allan Murphy（1993）")])],
   sources=["brier-1950-verification-forecasts-expressed-terms", "tetlock-2015-superforecasting-art-science-prediction"],
   takeaway_en="Be as definite as your track record allows, and remember that an accurate forecast can still be useless to the person who has to decide.",
   takeaway_zh="在你的命中记录允许的范围内尽量明确；也要记住，一个准确的预测对要作决定的人来说仍可能毫无用处。",
   family="quality"),
]
