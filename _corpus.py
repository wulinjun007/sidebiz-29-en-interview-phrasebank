# -*- coding: utf-8 -*-
# 语料全部由作者自写（2026-12-17，上海时间）。不来自付费课程或任何公司内部资料。
import json
P=[]
def ph(id,scene,en,zh,note,slots=None,literal=None,tags=()):
    P.append(dict(id=id,scene=scene,kind="phrase",en=en,zh=zh,note=note,slots=slots or {},literal=literal,tags=list(tags)))
def qa(id,scene,q,qzh,frame,en,zh,note,slots=None,tags=()):
    P.append(dict(id=id,scene=scene,kind="qa",q=q,qzh=qzh,frame=frame,en=en,zh=zh,note=note,slots=slots or {},literal=None,tags=list(tags)))

# ---------- portfolio 作品集叙述 ----------
ph("PF01","portfolio","I'll walk you through {project}, starting with the problem and ending with what I'd change today.",
   "我按「问题 → 过程 → 现在会怎么改」带你看 {project}。","开场先给路线图，面试官知道你要讲多久、讲到哪。",
   {"project":["a shop redesign for a mobile RPG","the settings menu for a racing game","a driver-profile concept for an in-car screen"]},
   "Now I will introduce my project to you.",["opening"])
ph("PF02","portfolio","My role was {role}; I owned {scope} and worked with {partners}.",
   "我的角色是 {role}，负责 {scope}，和 {partners} 合作。","先说清边界：哪些是你做的，哪些是团队做的。",
   {"role":["lead interaction designer","the only UX designer on a 12-person team","interaction designer for the UI pod"],
    "scope":["the flows and the prototype","the HUD layout and its states","research synthesis and the final specs"],
    "partners":["two engineers and a PM","the art director and the client team","QA and the localization team"]},
   "I was responsible for all the design.",["role"])
ph("PF03","portfolio","The core problem was that {who} couldn't {task} without {pain}.",
   "核心问题是：{who} 在不 {pain} 的情况下无法 {task}。","用一个人 + 一个动作 + 一个阻碍描述问题，比「体验不好」具体。",
   {"who":["new players","returning players","drivers"],"task":["find the upgrade they needed","change a setting mid-match","adjust the climate while driving"],
    "pain":["opening three nested menus","pausing the game","looking away from the road for several seconds"]},
   "The user experience was not good.",["problem"])
ph("PF04","portfolio","We framed success as {metric}, and we agreed on that before any mockups.",
   "我们把成功定义为 {metric}，并且在出图前就和团队对齐了。","说明指标是事先定的，不是事后挑好看的。",
   {"metric":["fewer taps to complete the purchase","a lower drop-off rate in the tutorial","task completion within a time budget in testing"]},
   None,["goal"])
ph("PF05","portfolio","I explored {n} directions and narrowed them down using {criteria}.",
   "我探索了 {n} 个方向，用 {criteria} 收敛。","展示发散 + 收敛，而且收敛有依据。",
   {"n":["three","four","five"],"criteria":["a quick hallway test with five players","engineering cost and the reading-time budget","the team's design principles"]},
   "I did many designs and chose the best one.",["process"])
ph("PF06","portfolio","The trade-off was {kept} versus {dropped}; we chose {kept} because {why}.",
   "取舍是 {kept} 还是 {dropped}；我们选了 {kept}，因为 {why}。","外企面试特别看重 trade-off，要说出放弃了什么。",
   {"kept":["fewer options on screen","a slower but safer confirmation step"],"dropped":["faster access for power users","a one-tap action"],
    "why":["most sessions were under two minutes","mistakes were expensive to undo"]},
   None,["tradeoff"])
ph("PF07","portfolio","Testing showed {finding}, so we {change}.",
   "测试显示 {finding}，所以我们 {change}。","证据 → 改动，一句话完成闭环。",
   {"finding":["players skipped the tooltip entirely","users mistook the icon for a delete button","the label was cut off in German"],
    "change":["moved the hint into the button label","replaced the icon with a text label","shortened the string and allowed two lines"]},
   "After the test, we found some problems and optimized them.",["evidence"])
ph("PF08","portfolio","The result was {result}. I can't share exact numbers, but the direction was clear.",
   "结果是 {result}。具体数字不便公开，但方向很明确。","保密时这样说，不要编数字。",
   {"result":["a noticeable drop in support tickets about the shop","higher completion of the onboarding flow","fewer mis-taps reported in playtests"]},
   None,["result","nda"])
ph("PF09","portfolio","If I did it again, I'd {redo} earlier.",
   "如果重来一次，我会更早地 {redo}。","主动复盘，显示成长型思维；不要说「没什么要改的」。",
   {"redo":["bring engineers into the sketching phase","test with players who had never seen the game","write down the edge cases"]},
   None,["reflection"])
ph("PF10","portfolio","This project is why I'm moving toward in-car UX: {bridge}.",
   "这个项目是我转向车载体验的原因：{bridge}。","游戏 → HMI 转型的桥接句，把旧经验翻译成新岗位关心的能力。",
   {"bridge":["both are about split attention and glanceable information","both punish a confusing state machine","in both, timing and feedback matter more than decoration"]},
   "Although I am a game designer, I want to try the car industry.",["transition","hmi"])

# ---------- STAR 行为面试 ----------
ph("ST01","star","The situation was {situation}.","当时的情况是 {situation}。","S：一句话交代背景，不要铺垫三分钟。",
   {"situation":["two weeks before a live event, the reward screen was still confusing","our team had no researcher and a fixed launch date"]},None,["S"])
ph("ST02","star","My task was to {task} without {constraint}.","我的任务是在不 {constraint} 的前提下 {task}。","T：任务 + 约束，约束让故事有张力。",
   {"task":["simplify the flow","get alignment on one direction"],"constraint":["delaying the release","adding engineering work"]},None,["T"])
ph("ST03","star","First, I {a1}. Then I {a2}.","首先我 {a1}，然后我 {a2}。","A：用 I 而不是 we，讲你本人的动作。",
   {"a1":["mapped every state the screen could be in","set up three short calls with the stakeholders"],
    "a2":["cut the states we didn't need","wrote a one-page proposal with two options"]},
   "We discussed together and solved it.",["A"])
ph("ST04","star","As a result, {result}, and the team kept {legacy} afterward.","结果 {result}，之后团队沿用了 {legacy}。","R：结果 + 留下的东西（流程、模板、规范）。",
   {"result":["we shipped on time","the number of open design bugs went down"],"legacy":["the state checklist","the review format"]},None,["R"])
ph("ST05","star","I disagreed with {who}, so I {action}.","我和 {who} 意见不同，所以我 {action}。","冲突题的核心：怎么分歧、怎么推进，而不是谁对谁错。",
   {"who":["the product manager","a senior engineer"],"action":["suggested we test both versions with five users","asked what risk they were most worried about"]},
   "I argued with my leader.",["conflict"])
ph("ST06","star","Looking back, I should have {lesson}.","回头看，我应该 {lesson}。","失败题：承认 + 学到什么，不推卸。",
   {"lesson":["flagged the risk a week earlier","checked the localization length before handoff"]},None,["failure"])
ph("ST07","star","That's the short version. Happy to go deeper into any part.","这是简短版，哪一部分都可以展开讲。","答完主动收尾，把节奏交还面试官。",{},
   "That's all, thank you.",["closing"])
ph("ST08","star","The hardest part wasn't the design; it was {hard}.","最难的不是设计本身，而是 {hard}。","引出协作或推动类细节，很受行为面试官欢迎。",
   {"hard":["getting three teams to agree on one definition of done","keeping the scope small once people got excited"]},None,["insight"])
ph("ST09","star","I didn't have the authority to decide, so I {influence}.","我没有决定权，所以我 {influence}。","「无权影响他人」类问题的万能开头。",
   {"influence":["brought data from the playtest to the review","made the trade-off visible in a simple table"]},None,["influence"])
ph("ST10","star","To be honest, the first version failed because {why}.","说实话，第一版失败了，因为 {why}。","主动讲失败显得可信；后面一定接修正动作。",
   {"why":["I designed for the happy path only","we tested with internal staff instead of real players"]},None,["failure"])

# ---------- 作品走查 walkthrough ----------
ph("WT01","walkthrough","Let me share my screen. You should see {what}.","我来共享屏幕，你应该能看到 {what}。","远程走查开场先确认对方看到的东西。",
   {"what":["the flow overview on the left","the first frame of the prototype"]},"Can you see my screen? Can you see it?",["remote","opening"])
ph("WT02","walkthrough","This is the entry point. Players land here after {trigger}.","这是入口，玩家在 {trigger} 之后来到这里。","按用户路径走，而不是按图层顺序讲。",
   {"trigger":["finishing a match","tapping the shop badge","the car finishes starting up"]},None,["flow"])
ph("WT03","walkthrough","Notice the {element}. It's there because {reason}.","注意这个 {element}，它存在是因为 {reason}。","每个元素都配理由，避免「我觉得好看」。",
   {"element":["empty state","progress bar","undo toast"],"reason":["new accounts have nothing to show yet","the download can take a while on mobile data","the action can't be reversed otherwise"]},
   "This design is beautiful and clear.",["rationale"])
ph("WT04","walkthrough","Here's what happens when things go wrong: {error}.","出错时会这样：{error}。","主动讲异常态，体现严谨。HMI 面试尤其看重。",
   {"error":["the payment times out and we keep the cart","the connection drops and the screen shows the last saved state"]},None,["edge-case","hmi"])
ph("WT05","walkthrough","I'll skip the visual polish and focus on {focus}, since that's where the decisions were.",
   "我跳过视觉细节，重点讲 {focus}，因为关键决策在那里。","控制时间：告诉对方你在取舍讲解内容。",
   {"focus":["the information hierarchy","the state transitions"]},None,["time"])
ph("WT06","walkthrough","This version is the one we shipped; this one is an earlier iteration we dropped.",
   "这个是上线版本，这个是我们放弃的早期版本。","对比放在一起讲，比单独展示终稿更有说服力。",{},None,["iteration"])
ph("WT07","walkthrough","For the motion, the goal was {goal}, not decoration.","动效的目的在于 {goal}，不是装饰。","动效设计师必备：说明动效的功能。",
   {"goal":["showing where the item went","confirming the input was received"]},"The animation makes it more cool.",["motion"])
ph("WT08","walkthrough","Good question. The short answer is {short}; the longer answer depends on {depends}.",
   "好问题。简短回答是 {short}；更完整的回答取决于 {depends}。","被追问时先给结论，争取思考时间。",
   {"short":["yes, for most players","we didn't test that"],"depends":["the platform","how often the setting changes"]},None,["followup"])
ph("WT09","walkthrough","I don't have that data, but here's how I'd find out: {how}.","我没有这个数据，但我会这样去查：{how}。","不知道时不要编；给出验证方法。",
   {"how":["a five-person test with a paper prototype","checking the event logs for that screen"]},"Maybe it is about 80%.",["honesty"])
ph("WT10","walkthrough","Let me pause here. Is this the level of detail you're looking for?","我先停一下，这个细节程度是你想要的吗？","讲到一半校准，避免讲偏。",{},None,["check-in"])

# ---------- 薪资沟通 salary ----------
ph("SA01","salary","Before we talk numbers, could you share the range budgeted for this role?",
   "在谈具体数字之前，可以先分享这个岗位的预算范围吗？","先问范围；有些地区招聘方会主动公布。",{},"How much money can you give me?",["range"])
ph("SA02","salary","Based on {basis}, I'm targeting a range of {range}, depending on the full package.",
   "基于 {basis}，我的期望范围是 {range}，具体看整体薪酬结构。","给范围而不是单个数；{range} 自己调研后填写（建议值）。",
   {"basis":["the scope we discussed","my research on similar roles in this region"],"range":["[your researched range]","[low]–[high] per year"]},None,["anchor"])
ph("SA03","salary","I'm flexible on {flex} if there's room on {room}.","如果 {room} 有空间，我可以在 {flex} 上灵活。","用交换代替让步。",
   {"flex":["the start date","the base salary"],"room":["the equity","the learning budget","remote days"]},None,["trade"])
ph("SA04","salary","Could you walk me through how {item} works here?","可以讲讲这里的 {item} 是怎么运作的吗？","弄清结构再谈数字。",
   {"item":["the bonus","equity vesting","the review cycle for raises"]},None,["package"])
ph("SA05","salary","I'd like a day to review the offer in full. When do you need an answer?",
   "我想用一天时间完整看一下 offer，你们需要什么时候答复？","不当场答应，也不显得犹豫。",{},"OK OK, I accept now.",["timing"])
ph("SA06","salary","I'm excited about the role. The one thing I'd like to discuss is {topic}.",
   "我对这个岗位很感兴趣，唯一想再讨论的是 {topic}。","先表达意愿，再聚焦一个点，语气合作而非对抗。",
   {"topic":["the base salary","the title level","the relocation support"]},None,["counter"])
ph("SA07","salary","Since this is a contract role, how are hours, invoicing and time zones handled?",
   "既然是合同岗，工时、开票和时区怎么安排？","海外远程合同岗常见问题；不涉及税务建议。",{},None,["contract","remote"])
ph("SA08","salary","That's lower than I expected. Is there flexibility, or is this the top of the band?",
   "这比我预期的低。还有弹性吗，还是已经是薪级上限？","礼貌但直接地确认还有没有空间。",{},"This is too low, I cannot accept.",["counter"])
ph("SA09","salary","Thanks for being open about it. Let me think and come back to you by {when}.",
   "谢谢你坦诚说明。我考虑一下，{when} 前回复你。","给出明确回复时间，体现专业。",{"when":["Friday","tomorrow afternoon"]},None,["closing"])
ph("SA10","salary","Could we put the agreed points in writing before I sign?","签之前能把谈好的几点写进书面文件吗？","口头承诺要落到书面。",{},None,["written"])

# ---------- 远程协作 remote ----------
ph("RM01","remote","Quick heads-up: I'll be offline from {from} to {to} my time, which is {tz}.",
   "提前说一下：我当地时间 {from} 到 {to} 不在线，我在 {tz}。","跨时区协作要主动说清自己的时间。",
   {"from":["12:00","18:30"],"to":["13:30","21:00"],"tz":["UTC+8","Shanghai time"]},None,["async","timezone"])
ph("RM02","remote","I've left comments on the file; the two blocking ones are marked {mark}.",
   "我在文件里留了评论，两个阻塞项标了 {mark}。","异步沟通：区分阻塞和非阻塞。",{"mark":["'blocker'","in red"]},"Please see my comments.",["async","review"])
ph("RM03","remote","To save us a meeting, here's a two-minute screen recording plus the decision I need: {decision}.",
   "为了省一次会，这是一段简短录屏，以及我需要你拍板的事：{decision}。","录屏 + 一个明确的问题，远程团队很喜欢。",
   {"decision":["option A or B by Thursday","whether we drop the tutorial skip"]},None,["async"])
ph("RM04","remote","Just to confirm my understanding: you'd like {summary}. Is that right?",
   "确认一下我的理解：你希望 {summary}，对吗？","复述确认，减少跨语言误会。",{"summary":["the dark mode first and the tablet layout later","fewer steps even if it means less customization"]},
   "I understand. No problem.",["clarify"])
ph("RM05","remote","I'm blocked on {blocker}. Could you help, or point me to the right person?",
   "我被 {blocker} 卡住了，你能帮忙或者告诉我该找谁吗？","说清卡点 + 求助对象。",{"blocker":["the final copy for the error states","access to the design system library"]},None,["blocker"])
ph("RM06","remote","Status update: {done} is done, {next} is next, and there's one risk: {risk}.",
   "进度更新：{done} 完成了，接下来做 {next}，有一个风险：{risk}。","三段式周报句，适合 Slack 线程。",
   {"done":["the flow map","the first prototype"],"next":["the usability test","the handoff specs"],"risk":["the API isn't ready","the test users may slip a week"]},None,["status"])
ph("RM07","remote","Sorry, my connection dropped. Could you repeat the last part?","抱歉，我的网络断了，能重复一下最后那部分吗？","远程面试/会议的救场句。",{},None,["meeting"])
ph("RM08","remote","I'm not a native speaker, so I'll sometimes ask you to rephrase. Thanks for bearing with me.",
   "我不是母语者，有时会请你换个说法，谢谢理解。","坦然说明，比硬撑更专业。",{},None,["meeting","language"])
ph("RM09","remote","Let's write the decision in the doc so the other time zone sees it in the morning.",
   "把决定写进文档，这样另一个时区的同事早上就能看到。","体现异步优先意识。",{},None,["async"])
ph("RM10","remote","I'd suggest we keep {channel} for decisions and chat for quick questions.",
   "建议我们用 {channel} 记录决策，聊天工具只放快速问题。","提出协作规则，显示你能自我管理。",{"channel":["the project doc","the design ticket"]},None,["process"])

# ---------- Q&A 20 ----------
qa("Q01","portfolio","Tell me about a project you're proud of.","讲一个你引以为傲的项目。",
   "问题（1 句）→ 你的角色 → 2 个关键决策 → 结果 → 现在会怎么改",
   "I'm proud of {project}. Players couldn't find upgrades, so I owned the redesign of the flow. Two decisions mattered: we cut the menu depth from three levels to one, and we kept prices visible on every card. Testing showed fewer people abandoned the shop. If I did it again, I'd involve engineers in the first sketches.",
   "我最自豪的是 {project}……","不要从「我毕业于…」开始；90 秒内讲完。",
   {"project":["a shop redesign for a mobile RPG","an in-game settings overhaul"]},["90s"])
qa("Q02","portfolio","Why are you moving from games to automotive?","为什么从游戏转到汽车？",
   "共同点 → 你已经具备的能力 → 你在补的差距 → 为什么是这家公司",
   "Games taught me to design for split attention and fast feedback, which is close to what drivers need. What I'm still building is knowledge of safety standards and long development cycles, so I've been studying driver-distraction guidelines and redesigning a climate panel as practice. Your team ships software updates to cars already on the road, and that loop is what I want to work on.",
   "游戏让我学会为分散注意力和快速反馈做设计……","承认差距 + 已在行动，比夸大更可信。",{},["transition","hmi"])
qa("Q03","portfolio","What would you do differently on this project?","这个项目你会怎么做得不一样？",
   "一个具体改动 → 原因 → 对结果的预期影响",
   "I'd test with real new players in week one instead of week four. We designed for people who already knew the game, so the first test surprised us. Testing earlier would have saved roughly one iteration, though I can't be sure.",
   "我会在第一周而不是第四周就找真实新玩家测试……","给出具体的改动，不要泛泛说「更多沟通」。",{},["reflection"])
qa("Q04","portfolio","How do you measure if a design worked?","你怎么判断设计是否成功？",
   "事前定义 → 定量信号 → 定性信号 → 什么情况算失败",
   "We agree on the signal before designing. For the shop, that was completion rate and support tickets. I pair the numbers with a few session recordings, because numbers tell you where, not why. If the metric doesn't move in two release cycles, we treat the design as wrong, not the users.",
   "我们在设计前就约定衡量信号……","「两个版本周期」只是示例阈值。",{},["metrics"])
qa("Q05","star","Tell me about a time you disagreed with a PM.","讲一次你和产品经理意见不合的经历。",
   "S/T 一句 → 分歧点 → 你的动作（测试/数据）→ 结果 → 关系如何",
   "Our PM wanted a pop-up for every reward. I thought it would interrupt matches. Instead of arguing, I suggested we test both with five players. Four out of five skipped the pop-ups, so we moved rewards to the end-of-match screen. We still work well together because the test made it about players, not about us.",
   "PM 想给每个奖励都弹窗……","「5 人测试」的数字是示例，讲你自己的真实经历。",{},["conflict"])
qa("Q06","star","Describe a failure.","讲一次失败。",
   "失败是什么 → 你的责任 → 修正 → 现在的习惯",
   "I handed off a settings screen without checking string lengths. In German, half the labels were cut off two days before release. That was my miss. We fixed it with shorter copy and two-line labels, and since then I test with the longest language first.",
   "我交付设置页时没检查字符串长度……","失败要真实且已经修正。",{},["failure"])
qa("Q07","star","How do you handle tight deadlines?","你怎么应对很紧的截止日期？",
   "先排序 → 砍范围的方法 → 透明沟通 → 一个例子",
   "I list what must ship and what can wait, then share that list early so nobody is surprised. On one live event, we shipped the reward flow and pushed the animation polish to the next patch. Nobody lost sleep over the cut, because we had agreed on it in advance.",
   "我先列出必须上线和可以延后的……","展示判断，而不是加班。",{},["priority"])
qa("Q08","star","Tell me about influencing without authority.","讲一次你在没有职权时影响别人的经历。",
   "目标 → 对方关心什么 → 你的材料 → 结果",
   "Engineering didn't want to add an undo step. I asked what worried them, and it was the save-state logic. I drew the three states we actually needed and showed that two already existed. They agreed to build it in the next sprint.",
   "工程师不想加撤销……","核心：先理解对方的顾虑。",{},["influence"])
qa("Q09","walkthrough","Walk me through your process on this screen.","讲讲你在这个页面上的设计过程。",
   "用户和场景 → 约束 → 方案对比 → 选择理由 → 验证",
   "The user is a driver at a red light with about ten seconds of attention. The constraint was one glance and one tap. I compared a grid and a list; the list won because labels stayed readable at arm's length. We checked it with a timed task in a parked car.",
   "用户是红灯前的驾驶者……","HMI 场景示例；数字要来自你自己的测试。",{},["process","hmi"])
qa("Q10","walkthrough","Why did you choose this layout over the alternative?","为什么选这个布局而不是另一个？",
   "两个方案的优点 → 决定性标准 → 放弃了什么",
   "Both worked. The tabbed version was faster for experts, but new players missed the second tab. Our main audience was new players, so we chose the single scroll and accepted a few extra swipes for experts.",
   "两个都能用……","讲清放弃了什么。",{},["tradeoff"])
qa("Q11","walkthrough","How did engineering constraints change your design?","工程约束怎么影响了你的设计？",
   "约束是什么 → 你何时知道 → 你怎么调整 → 学到什么",
   "The animation budget on older phones was tight, which I learned in week two. We replaced the 3D card flip with a simple fade and kept the meaning: the card is now yours. Since then I ask about performance limits in the kickoff.",
   "老手机上的动画性能预算很小……","说明你把约束当成设计输入。",{},["constraints"])
qa("Q12","walkthrough","What would you test next?","下一步你会测试什么？",
   "最不确定的假设 → 最便宜的测试 → 成功标准",
   "The riskiest assumption is that drivers understand the icon without a label. The cheapest test is a five-second recognition test with ten people. If fewer than eight get it right, we add the label back.",
   "最大的风险假设是……","「10 人 / 8 人」是建议阈值，不是行业标准。",{},["testing"])
qa("Q13","salary","What are your salary expectations?","你的薪资期望是多少？",
   "感谢 → 先问范围 → 给范围（建议值，自己调研）→ 强调整体",
   "Thanks for asking. Could you share the budgeted range first? Based on the scope we discussed and my research on similar roles, I'm looking at [your range], depending on the full package.",
   "谢谢。能先分享预算范围吗？……","[your range] 需要你自己按地区调研填入。",{},["range"])
qa("Q14","salary","Our offer is X. Does that work for you?","我们的报价是 X，可以吗？",
   "感谢 → 表达意愿 → 一个具体请求 → 给时间",
   "Thank you, I'm excited about the team. Based on the scope, I was hoping for something closer to [number]. Is there flexibility on the base, or could we look at a signing bonus instead? I can confirm by Friday.",
   "谢谢，我很期待加入团队……","一次只谈一个点。",{},["counter"])
qa("Q15","salary","Are you interviewing elsewhere?","你在面别的公司吗？",
   "诚实 → 不透露细节 → 表达偏好",
   "Yes, I'm in a few conversations, which is normal at this stage. This role is my first choice because of the in-car work, so I'd like to understand your timeline.",
   "是的，我在和几家沟通……","不撒谎，也不报其他公司名。",{},["honesty"])
qa("Q16","salary","Would you accept a contractor arrangement?","你接受合同工形式吗？",
   "可以/不可以 → 需要澄清的条款 → 期待",
   "I'm open to it. I'd want to understand the hourly or monthly rate, the invoicing schedule, and whether there's a path to a full-time role. I'd also check the tax side with a local advisor.",
   "我可以考虑……","税务问题请咨询专业人士，这里只练表达。",{},["contract"])
qa("Q17","remote","How do you work across time zones?","你怎么跨时区工作？",
   "重叠时间 → 异步工具 → 决策记录 → 例子",
   "I protect two overlap hours for live discussion and move everything else to async. Decisions go into the doc, not the chat, so the other side can catch up in the morning. On my last project, that cut our weekly calls from four to two.",
   "我保留两个小时的重叠时间……","最后一句的数字要换成你自己的真实情况。",{},["timezone"])
qa("Q18","remote","How do you give feedback remotely?","你怎么远程给反馈？",
   "写在对象旁边 → 区分阻塞 → 给理由 → 必要时语音",
   "I comment directly on the frame, mark what's blocking and what's optional, and give a reason for each. If a thread goes past three replies, I suggest a ten-minute call.",
   "我直接在画板上评论……","「三条回复」是建议规则。",{},["feedback"])
qa("Q19","remote","How do you stay visible when working remotely?","远程工作时你怎么保持存在感？",
   "定期更新 → 展示过程 → 主动求反馈",
   "I post a short update every Friday: what's done, what's next, one risk. I also share work in progress early, even when it's rough, so people can react before it's expensive to change.",
   "我每周五发简短更新……","",{},["status"])
qa("Q20","remote","What's your English level for daily work?","你日常工作的英语水平如何？",
   "诚实评估 → 已做的准备 → 应对方法",
   "I work comfortably in written English and I'm improving my speaking. I prepare key points before meetings, and I confirm decisions in writing afterward, so nothing gets lost in translation.",
   "我书面英语工作很顺畅，口语在提升……","诚实，不夸大；面试官能听出来。",{},["language"])


WHY={
 "PF01":"「介绍项目」没告诉对方要讲什么、讲多久；英文面试习惯先给路线图。",
 "PF02":"all the design 说不清边界，面试官会追问「那工程师和 PM 做了什么」。",
 "PF03":"「体验不好」是结论，不是问题；英文里要说谁、做不了什么、卡在哪。",
 "PF05":"many 和 the best 都没有依据，听起来是自夸，不是收敛过程。",
 "PF07":"optimized 是中文「优化」的直译，英文面试里太空泛；要说具体改了什么。",
 "PF10":"Although… I want to try 像在请求机会；要讲旧经验怎么迁移。",
 "ST03":"全程 we，听不出你本人做了什么；STAR 的 A 要用 I。",
 "ST05":"argued 带对抗感，leader 在英文职场里也不常这样称呼上级。",
 "ST07":"That's all 会让对话突然结束；把节奏交还给面试官更自然。",
 "WT01":"重复确认显得紧张；一次说清对方应该看到什么即可。",
 "WT03":"beautiful and clear 是自评，没有理由；面试官要听元素为什么存在。",
 "WT07":"more cool 语法不对，也没说明动效的功能。",
 "WT09":"没有数据时猜一个数字，被追问来源就露馅。",
 "SA01":"太直接，像在讨价还价；先问预算范围更职业。",
 "SA05":"当场答应，失去看完整 offer 的机会；OK OK 也显得急。",
 "SA08":"直接拒绝会关上谈判的门；先确认还有没有空间。",
 "RM02":"对方不知道哪些评论必须处理、哪些可以忽略。",
 "RM04":"No problem 并没有确认理解了什么；跨语言协作要复述。",
}
for _p in P:
    if _p["id"] in WHY: _p["why"]=WHY[_p["id"]]

SCENES={"portfolio":"作品集叙述","star":"STAR 行为面试","walkthrough":"作品走查","salary":"薪资沟通","remote":"远程协作"}
if __name__=="__main__":
    data={"version":"0.1.0","written_at":"2026-12-17（上海时间）","author":"自写语料，未经母语者校对","scenes":SCENES,"items":P}
    json.dump(data,open("data/corpus.json","w"),ensure_ascii=False,indent=1)
    open("data/corpus.js","w").write("window.CORPUS="+json.dumps(data,ensure_ascii=False)+";\n")
    from collections import Counter
    print(len(P),Counter((p["scene"],p["kind"]) for p in P))
