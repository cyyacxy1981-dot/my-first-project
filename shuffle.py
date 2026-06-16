import random
import re
import sys

items = """blue-collar /ˌbluː ˈkɒlə(r)/ adj. 蓝领的；体力劳动的
manual labor 体力劳动；手工劳作
rhyming /ˈraɪmɪŋ/ adj. 押韵的；作诗的；v. 押韵；使押韵（rhyme 的现在分词）
retail /ˈriːteɪl/ n. 零售；零售业；v. 零售；以……价格销售；adj. 零售的
skimming /ˈskɪmɪŋ/ adj. 快速浏览；略读；撇去浮沫；n. 掠取；脱脂
penetration /ˌpenəˈtreɪʃn/ n. 渗透；穿透；洞察力；市场占有率
diligently /ˈdɪlɪdʒəntli/ adv. 勤奋地；孜孜不倦地
transcripts /ˈtrænskrɪpts/ n. 成绩单；文字副本；誊本（transcript 复数）
poll /pəʊl/ n. 民意调查；投票；选举票数；v. 投票；进行民意测验
toll /təʊl/ n. 通行费；损失；伤亡人数；v. 鸣钟；敲钟
mutation /mjuːˈteɪʃn/ n. 突变；变异；基因突变；变化
point mutations 点突变（是基因突变里的一种具体类型：只指 DNA 上单个碱基对 发生替换、插入或缺失，只变一个位点）
gene mutations 基因突变；基因变异（复数形式，泛指各类基因突变）
conscious /ˈkɒnʃəs/ adj. 有意识的；清醒的；意识到的；故意的
optimized /ˈɒptɪmaɪzd/ adj. 优化的；最佳化的；v. 优化；使完善（optimize 的过去式和过去分词）
biomedical /ˌbaɪəʊˈmedɪkl/ adj. 生物医学的
biochemistry /ˌbaɪəʊˈkemɪstri/ n. 生物化学
genome /ˈdʒiːnəʊm/ n. 基因组；染色体组
feasible /ˈfiːzəbl/ adj. 可行的；行得通的；合理的
skeptical /ˈskeptɪkl/ adj. 怀疑的；多疑的
therapeutic /ˌθerəˈpjuːtɪk/ adj. 治疗的；有疗效的；疗养的；n. 治疗药物；治疗剂
base editors 碱基编辑器
sequence /ˈsiːkwəns/ n. 序列；顺序；连续；v. 按顺序排列；测定基因序列
chemically /ˈkemɪkli/ adv. 化学上地；用化学方法
Nevertheless /ˌnevəðəˈles/adv. 然而；尽管如此；不过
proposal /prəˈpəʊzl/n. 提议；建议；求婚；提案
mass /mæs/n. 大量；群众；质量；块；adj. 大规模的；群众的；批量的
index /ˈɪndeks/n. 指数；索引；指标；标志；v. 编入索引；标示
obesity /əʊˈbiːsəti/n. 肥胖；肥胖症
waistline /ˈweɪstlaɪn/n. 腰围；腰身部分
preclinical /ˌpriːˈklɪnɪkl/adj. 临床前的；潜伏期的
excess /ɪkˈses/n. 过量；过剩；多余；adj. 额外的；过量的；多余的
diabetes /ˌdaɪəˈbiːtiːz/n. 糖尿病
reinterpreting /ˌriːɪnˈtɜːprɪtɪŋ/v. 重新解读；重新诠释（reinterpret 的现在分词）
embarrassing /ɪmˈbærəsɪŋ/adj. 令人尴尬的；使人难堪的
ingredients /ɪnˈɡriːdiənts/n. 原料；食材；要素（ingredient 的复数）
fare /feə(r)/n. 车费；票价；食物；v. 进展；表现
expectation /ˌekspekˈteɪʃn/n. 期待；期望；预期
perception /pəˈsepʃn/n. 看法；感知；洞察力
embracing /ɪmˈbreɪsɪŋ/v. 拥抱；欣然接受；包含（embrace 的现在分词）
stereotyped /ˈsteriətaɪpt/adj. 刻板的；老套的；有成见的
bland /blænd/adj. 平淡的；乏味的；清淡的
uninspiring /ˌʌnɪnˈspaɪərɪŋ/adj. 无趣的；缺乏灵感的；不鼓舞人心的
mushy /ˈmʌʃi/adj. 糊状的；软黏的；多愁善感的
reinforce /ˌriːɪnˈfɔːs/v. 加强；强化；加固
vibrant /ˈvaɪbrənt/adj. 充满活力的；色彩鲜艳的；响亮的
intricate /ˈɪntrɪkət/adj. 复杂精细的；错综复杂的
garnishes /ˈɡɑːnɪʃɪz/n. 装饰菜；点缀物（garnish 的复数）；v. 装饰；点缀（garnish 的第三人称单数）
high-end /ˌhaɪ ˈend/adj. 高端的；高档的
stark /stɑːk/adj. 明显的；赤裸裸的；简朴的；荒凉的
plainness /ˈpleɪnnəs/n. 平淡；朴素；简单
viral /ˈvaɪrəl/adj. 病毒的；爆红的；广为传播的
fame /feɪm/n. 名声；名望；声誉
greasy /ˈɡriːsi/adj. 油腻的；多脂的；滑溜溜的
reflecting /rɪˈflektɪŋ/v. 反射；反映；思考（reflect 的现在分词）
fascination /ˌfæsɪˈneɪʃn/n. 着迷；酷爱；魅力
revival /rɪˈvaɪvl/n. 复兴；复苏；重演；苏醒
cuisine /kwɪˈziːn/n. 菜肴；烹饪；烹饪风格
influential /ˌɪnfluˈenʃl/adj. 有影响力的；有权势的
aesthetic /iːsˈθetɪk/adj. 审美的；美观的；n. 美学；审美观念
letting it be 顺其自然；随它去
grass-fed /ɡrɑːs fed/adj. 食草饲养的
oxtail /ˈɒksteɪl/n. 牛尾
oyster /ˈɔɪstə(r)/n. 牡蛎；蚝
executive-leadership n. 高管领导力；执行领导能力
consultancy /kənˈsʌltənsi/ n. 咨询公司；顾问工作；咨询服务
Olympian /əˈlɪmpiən/ n. 奥运会选手；adj. 奥林匹克的；威严的；非凡的
gymnast /ˈdʒɪmnæst/ n. 体操运动员
triumphant /traɪˈʌmfənt/ adj. 胜利的；得意洋洋的；成功的
podium /ˈpəʊdiəm/ n. 领奖台；讲台；平台
resilient /rɪˈzɪliənt/ adj. 有弹性的；坚韧的；适应性强的
tailored /ˈteɪləd/ adj. 量身定制的；特制的；合身的
cliche /ˈkliːʃeɪ/ n. 陈词滥调；老生常谈；adj. 陈腐的；老套的
benchmark /ˈbentʃmɑːk/ n. 基准；标准；标杆；v. 以……为标准；衡量
equivalent /ɪˈkwɪvələnt/ n. 等价物；对应物；adj. 相等的；等价的；同等的
immense /ɪˈmens/ adj. 巨大的；极大的；无限的
parallel /ˈpærəlel/ n. 相似之处
determination /dɪˌtɜːmɪˈneɪʃn/ n. 决心；坚定；测定
workforce /ˈwɜːkfɔːs/ n. 劳动力；全体员工；劳动人口
elite /eɪˈliːt/ adj. 精英的；精锐的；n. 精英；上层人士
singlet /ˈsɪŋɡlət/ n. 运动背心；无袖汗衫
cut corners 偷工减料；走捷径；投机取巧
toxic /ˈtɒksɪk/ adj. 有毒的；有害的；令人不快的；n. 毒物
outright /ˈaʊtraɪt/ adj. 公然的；彻底的；直率的；adv. 完全地；立刻；直率地
draw on 借鉴；利用
pull out of 退出；撤出
rest on 依靠；基于
build to 为…… 逐步筹备；朝着…… 推进
be blessed with 有幸拥有；天生具备
get the best out of 充分发挥…… 的能力
in pursuit of 追求；追寻
turn up 出席；到场
booster /ˈbuːstə(r)/n. 助推器；升压器；支持者
splashdown /ˈsplæʃdaʊn/n. （航天器的）溅落；溅落地点
liftoff /ˈlɪftɒf/n. （火箭、航天器的）发射；起飞
mechanical /məˈkænɪkl/adj. 机械的；力学的；呆板的
gulf /ɡʌlf/n. 海湾；鸿沟；分歧
ultimate /ˈʌltɪmət/adj. 最终的；极限的；根本的；n. 终极；顶点
settle /ˈsetl/v. 定居；解决；安顿
ruinous /ˈruːɪnəs/ adj. 毁灭性的；导致破产的
discipline /ˈdɪsəplɪn/ n. 纪律；训练；学科
distinction /dɪˈstɪŋkʃən/ n. 区别；差别
thread /θred/ n. 线索；头绪；线
acquisition /ˌækwɪˈzɪʃən/ n. 获得；收购
transformative /trænsˈfɔːmətɪv/ adj. 变革性的；有改造作用的
confront /kənˈfrʌnt/ v. 面对；遭遇
statistics /stəˈtɪstɪks/ n. 统计数据
psychologist /saɪˈkɒlədʒɪst/ n. 心理学家
authentic /ɔːˈθentɪk/ adj. 真实的；正宗的
navigate /ˈnævɪɡeɪt/ v. 导航；找到正确路线
dialect /ˈdaɪəlekt/ n. 方言
seasoned /ˈsiːzənd/ adj. 经验丰富的；老练的
beforehand /bɪˈfɔːhænd/ adv. 事先；预先
modestly /ˈmɒdɪstli/ adv. 谦虚地；朴素地
norm /nɔːm/ n. 规范；准则
perspective /pəˈspektɪv/ n. 视角；观点
profound /prəˈfaʊnd/ adj. 深刻的；深远的
embark /ɪmˈbɑːk/ v. 开始；上船（船、飞机等）
be expected to do sth. 被期望做某事；应该做某事
have a/an impact (on) 对……有影响
embark on 开始（一段旅程、事业等）
hygiene /ˈhaɪdʒiːn/ n. 卫生
bacteria /bækˈtɪəriə/ n. 细菌（复数）
poisoning /ˈpɔɪzənɪŋ/ n. 中毒
pneumonia /njuːˈməʊniə/ n. 肺炎
microbe /ˈmaɪkrəʊb/ n. 微生物
intimidated /ɪnˈtɪmɪdeɪtɪd/ adj. 害怕的；被恐吓的
overreach /ˌəʊvəˈriːtʃ/ n./v. 过度伸张；不自量力
fatigue /fəˈtiːɡ/ n. 疲劳
appetite /ˈæpɪtaɪt/ n. 食欲
maintain a healthy relationship with 与……保持健康的关系
oddly /ˈɒdli/ adv. 奇怪地；古怪地
premature /ˈpremətʃə/ adj. 过早的；早产的
additive /ˈædətɪv/ n. 添加剂
flavor enhancer 增味剂
stabilizer /ˈsteɪbəlaɪzə/ n. 稳定剂
preservative /prɪˈzɜːvətɪv/ n. 防腐剂
dietitian /ˌdaɪəˈtɪʃən/ n. 营养师
shelf life 保质期
inflammation /ˌɪnfləˈmeɪʃən/ n. 炎症
insulin /ˈɪnsjʊlɪn/ n. 胰岛素
visceral /ˈvɪsərəl/ adj. 内脏的
fat buildup 脂肪堆积
cumulative /ˈkjuːmjʊlətɪv/ adj. 累积的
metabolically /ˌmetəˈbɒlɪkli/ adv. 新陈代谢地
fortified /ˈfɔːtɪfaɪd/ adj. 营养强化的
frosted /ˈfrɒstɪd/ adj. 有糖霜的；结霜的
pastry /ˈpeɪstri/ n. 糕点
be attributed to 归因于
contribute to 导致；促成
make up 构成；组成
shave /ʃeɪv/ v. 剃；刮（胡须）；削去 n. 刮脸
shave years off 削减年限
submit /səbˈmɪt/ v. 提交；屈服
restrict /rɪˈstrɪkt/ v. 限制
intake /ˈɪnteɪk/ n. 摄入量
occasional /əˈkeɪʒənəl/ adj. 偶尔的
eventual /ɪˈventʃʊəl/ adj. 最终的
deliberately /dɪˈlɪbərətli/ adv. 故意地
deduction /dɪˈdʌkʃn/n. 演绎；推论；扣除
assess /əˈses/v. 评估；评定；估算
intense /ɪnˈtens/adj. 强烈的；紧张的；热切的
executive /ɪɡˈzekjətɪv/adj. 行政的；执行的 n. 高管；主管
be devoted to 致力于；专门讲述；专注于
consequences /ˈkɒnsɪkwənsɪz/n. 后果；影响（consequence 复数）
guilt /ɡɪlt/n. 内疚；愧疚感
soreness /ˈsɔːnəs/n. 疼痛；酸痛
imposed /ɪmˈpəʊzd/adj. 强加的；被迫的 v. 强制推行（impose 过去分词）
surveyed /səˈveɪd/v. 调查；审视；测量 adj. 被调查的
leave much to be desired 尚有不足；不尽如人意
those surveyed 受访者
distinguish /dɪˈstɪŋɡwɪʃ/v. 区分；辨别；使出众
distinguish between A and B 区分 A 与 B
be linked with 与…… 有关联；和…… 相连
be linked to 与…… 相联系；连接到
gym-goer n. 常去健身房的人；健身爱好者
engineered /ˌendʒɪˈnɪəd/ v. 设计；策划；精心安排 adj. 工程制造的
preventive /prɪˈventɪv/ adj. 预防的；预防性的 n. 预防措施；预防药
significantly /sɪɡˈnɪfɪkəntli/ adv. 显著地；明显地；值得注意地
dietary /ˈdaɪətri/ adj.饮食的、膳食的 n.规定食谱
chronic /ˈkrɒnɪk/ adj. 慢性的；长期的
lifespan /ˈlaɪfspæn/ n. 寿命；使用期限
protein /ˈprəʊtiːn/ n. 蛋白质
low-sugar protein bar 低糖蛋白棒
occasionally /əˈkeɪʒənəli/ adv. 偶尔；
journal /ˈdʒɜːnl/ n.期刊；日记；日志
tracks with 符合、印证、跟...说法一致
enhancer /ɪnˈhɑːnsə(r)/n. 增强剂；增效物
cereals /ˈsɪəriəlz/ n.谷物；麦片
reassuring /ˌriːəˈʃʊərɪŋ/adj. 令人安心的；使人宽慰的
kickoff /ˈkɪkɒf/n. （比赛的）开球；启动；开始
intellectual /ˌɪntəˈlektʃuəl/adj. 智力的；理智的 n. 知识分子
keynote /ˈkiːnəʊt/n. 主旨；主题演讲
alumni /əˈlʌmnaɪ/n. 校友（alumnus 的复数形式）
sessions /ˈseʃənz/n. 会议；学期；会话（session 的复数形式）
exceptionally /ɪkˈsepʃənəli/adv. 异常地；特别地；例外地
environmentalism /ɪnˌvaɪrənˈmentəlɪzəm/n. 环境保护主义；环保论
intersect /ˌɪntəˈsekt/v. 相交；交叉；横断
integral /ˈɪntɪɡrəl/adj. 完整的；构成整体所必需的 n. 积分；整体
faculty /ˈfækəlti/n. 全体教员；（大学的）系；能力
fall /fɔːl/v. 落下；跌倒；下降 n. 秋天；跌倒；瀑布
Summit /ˈsʌmɪt/n. summit（大写 S 时也可指特定峰会）；山顶；峰会；顶点
components /kəmˈpəʊnənts/n. 组件；零件；组成部分（component 的复数形式）
unleashing /ʌnˈliːʃɪŋ/v. 释放；发泄；发动（unleash 的现在分词）
nonlinear /nɒnˈlɪniə(r)/adj. 非线性的；不按逻辑发展的
premed /ˈpriːmed/n. 医学预科（pre-medical 的缩写）
put away 把...收起来；储存；放弃
put out 熄灭；出版；伸出；惹恼
put off 推迟；拖延；使反感
put down 放下；写下；镇压；贬低
complexion /kəmˈplekʃn/n. 肤色；面色；局面；性质
embroidery /ɪmˈbrɔɪdəri/n. 刺绣；刺绣品；装饰性细节
radiance /ˈreɪdiəns/n. 光辉；光彩；辐射；容光焕发
spiritual /ˈspɪrɪtʃuəl/adj. 精神的；心灵的；宗教的；非物质的
smoggy /ˈsmɒɡi/adj. 烟雾弥漫的；有雾霾的
stunning /ˈstʌnɪŋ/adj. 令人震惊的；极美的；绝妙的
principles /ˈprɪnsəplz/n. 原则；原理；准则（principle 的复数形式）
originate /əˈrɪdʒɪneɪt/v. 起源；发源；创立；产生
commerce /ˈkɒmɜːs/n. 商业；贸易；商务
participate /pɑːˈtɪsɪpeɪt/v. 参与；参加；分享
imply /ɪmˈplaɪ/v. 暗示；意味；表明；必然包含
accountancy /əˈkaʊntənsi/n. 会计工作；会计学；会计职业
leading up （短语）在...之前；临近；作为...的前奏
election /ɪˈlekʃn/n. 选举；推选；当选
barrage /ˈbærɑːʒ/n. 一连串；接二连三；弹幕；齐射
a barrage of （短语）一连串的；接二连三的
studio /ˈstjuːdiəʊ/n. 工作室；画室；演播室；录音室
meticulously /məˈtɪkjələsli/adv. 细致地；一丝不苟地；精心地
stroke /strəʊk/n. 笔触；一笔；击打；中风
sculpture /ˈskʌlptʃə(r)/n. 雕塑；雕刻品；雕塑作品；雕刻艺术
piercing /ˈpɪəsɪŋ/adj. 尖锐的；刺骨的；穿透的；敏锐的
consistent /kənˈsɪstənt/adj. 一贯的；始终如一的；一致的；连续的
innovative /ˈɪnəveɪtɪv/adj. 创新的；革新的；新颖的
protocol /ˈprəʊtəkɒl/n. 协议；议定书；实验方案；礼仪
mutual /ˈmjuːtʃuəl/adj. 相互的；彼此的；共同的
missile /ˈmɪsaɪl/n. 导弹；投射物；发射物
moist /mɔɪst/adj. 潮湿的；微湿的；湿润的
radium /ˈreɪdiəm/n. 镭（化学元素）
referee /ˌrefəˈriː/n. 裁判；仲裁人；调解人；介绍人
sleeve /sliːv/n. 袖子；套管；套筒
radiation /ˌreɪdiˈeɪʃn/n. 辐射；放射线；放射物；辐射能
subscribe /səbˈskraɪb/v. 订阅；订购；同意；签署；捐助
summit /ˈsʌmɪt/n. 峰会；顶点；山顶；最高级会议
substitute /ˈsʌbstɪtjuːt/v. 代替；替换；用...代替 n. 代替者；替代品
extend /ɪkˈstend/v. 延伸；扩展；延长；伸出；提供
stretch /stretʃ/v. 拉伸；伸展；拉长；使竭尽所能；延伸 n. 伸展；弹性；一片；一段时间
conclude /kənˈkluːd/v. 得出结论；结束；推断；缔结
hypothesis /haɪˈpɒθəsɪs/n. 假设；假说；猜想
responsive /rɪˈspɒnsɪv/adj. 反应灵敏的；响应的；易受影响的
subtle /ˈsʌtl/adj. 微妙的；不易察觉的；巧妙的；含蓄的
spit-roasted /ˈspɪt rəʊstɪd/adj. 用烤叉烤制的；明火烤制的
signature /ˈsɪɡnətʃə(r)/n. 签名；署名；特征；识别标志
spray /spreɪ/v. 喷；喷洒；扫射 n. 喷雾；浪花；喷剂
stem /stem/n. 茎；干；词干；柄 v. 起源于；遏制；阻止
strait /streɪt/n. 海峡；狭窄水道；困境；窘迫 adj. 狭窄的；困难的
stationery /ˈsteɪʃənri/n. 文具；信纸；信笺
virtue /ˈvɜːtʃuː/n. 美德；优点；长处；德行
vain /veɪn/adj. 徒劳的；虚荣的；自负的；无结果的"""

lines = items.strip().split('\n')

def extract_term(line):
    line = line.strip()
    if '/' in line:
        return line[:line.index('/')].strip()
    match = re.search(r'[一-鿿]', line)
    if match:
        return line[:match.start()].strip()
    return line.strip()

parsed = []
for line in lines:
    term = extract_term(line)
    parsed.append((term, line))

random.seed(42)
shuffled = list(parsed)

def has_original_adjacency(shuffled, original):
    orig_pairs = set()
    for i in range(len(original) - 1):
        orig_pairs.add((original[i][0], original[i+1][0]))
    for i in range(len(shuffled) - 1):
        pair = (shuffled[i][0], shuffled[i+1][0])
        if pair in orig_pairs or (pair[1], pair[0]) in orig_pairs:
            return True
    return False

max_attempts = 10000
attempt = 0
while attempt < max_attempts:
    random.shuffle(shuffled)
    if not has_original_adjacency(shuffled, parsed):
        break
    attempt += 1

if attempt >= max_attempts:
    print("Warning: Could not eliminate all original adjacencies", file=sys.stderr)

import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("一、默写版")
print()
for i, (term, _) in enumerate(shuffled, 1):
    print(f"{i}. {term} __________________")

print()
print()

print("二、答案批改版")
print()
for i, (_, full) in enumerate(shuffled, 1):
    print(f"{i}. {full}")
