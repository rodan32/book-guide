from pathlib import Path

ROOT = Path('/home/ubuntu/dostoevsky-literary-guide')

def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + '\n', encoding='utf-8')

write('shared/literaryData.ts', r'''
export type ContentCategory = "characters" | "places" | "plotPoints" | "relationships";

export type CharacterEntry = {
  id: string;
  name: string;
  role: string;
  description: string;
  traits: string[];
};

export type PlaceEntry = {
  id: string;
  name: string;
  description: string;
  significance: string;
};

export type PlotPointEntry = {
  id: string;
  label: string;
  title: string;
  summary: string;
  anchors: string[];
};

export type RelationshipEntry = {
  id: string;
  sourceId: string;
  sourceLabel: string;
  sourceType: "character" | "place" | "plot";
  targetId: string;
  targetLabel: string;
  targetType: "character" | "place" | "plot";
  relation: string;
  explanation: string;
};

export type BookEntry = {
  id: string;
  slug: string;
  title: string;
  shortTitle: string;
  authorId: string;
  authorName: string;
  originalTitle: string;
  publication: string;
  setting: string;
  editorialDeck: string;
  overview: string;
  themes: string[];
  structureNote: string;
  characters: CharacterEntry[];
  places: PlaceEntry[];
  plotPoints: PlotPointEntry[];
  relationships: RelationshipEntry[];
};

export type AuthorEntry = {
  id: string;
  name: string;
  displayName: string;
  years: string;
  description: string;
  books: BookEntry[];
};

export type SearchResult = {
  id: string;
  bookSlug: string;
  bookTitle: string;
  authorName: string;
  category: Exclude<ContentCategory, "relationships">;
  title: string;
  excerpt: string;
  href: string;
};

const dosto: Omit<BookEntry, "authorId" | "authorName">[] = [
  {
    id: "crime-punishment",
    slug: "crime-and-punishment",
    title: "Crime and Punishment",
    shortTitle: "Crime",
    originalTitle: "Преступление и наказание",
    publication: "Serialized in 1866; book edition 1867",
    setting: "Saint Petersburg, with an epilogue in Siberia",
    editorialDeck: "A feverish moral anatomy of murder, confession, poverty, and spiritual regeneration.",
    overview: "Rodion Raskolnikov, an impoverished former law student in Saint Petersburg, murders the pawnbroker Alyona Ivanovna and her half-sister Lizaveta after convincing himself that an extraordinary person may transgress ordinary morality for a higher purpose. The novel follows the collapse of that theory under guilt, compassion, investigation, and Sonya Marmeladova's redemptive pressure toward confession.",
    themes: ["guilt and confession", "poverty", "utilitarian rationalism", "spiritual rebirth", "urban alienation"],
    structureNote: "Six parts and an epilogue, with plot pressure moving from crime to psychological punishment, investigation, confession, and Siberian renewal.",
    characters: [
      { id: "raskolnikov", name: "Rodion Romanovich Raskolnikov", role: "Protagonist; former law student and murderer", description: "Raskolnikov is intellectually proud, destitute, and divided against himself. His theory of the extraordinary person gives him a rationale for murder, but his conscience and compassion repeatedly betray the theory's emptiness.", traits: ["brilliant", "isolated", "feverish", "proud", "morally divided"] },
      { id: "sonya", name: "Sofya Semyonovna Marmeladova", role: "Spiritual counterforce and guide to confession", description: "Sonya sacrifices herself to support the Marmeladov family and becomes the novel's most steadfast figure of humility, faith, and compassion. Her reading of Lazarus and her insistence on confession help guide Raskolnikov toward moral rebirth.", traits: ["compassionate", "faithful", "self-sacrificing", "resilient"] },
      { id: "razumikhin", name: "Dmitri Prokofych Razumikhin", role: "Raskolnikov's loyal friend", description: "Razumikhin is practical, generous, and good-humored. He nurses Raskolnikov through illness and becomes a stabilizing ally for Pulcheria Alexandrovna and Dunya.", traits: ["loyal", "energetic", "honest", "practical"] },
      { id: "dunya", name: "Avdotya Romanovna Raskolnikova", role: "Raskolnikov's sister", description: "Dunya is intelligent, self-possessed, and morally firm. Her proposed marriage to Luzhin and her confrontation with Svidrigailov test the novel's recurring questions about sacrifice and coercion.", traits: ["dignified", "courageous", "self-sacrificing", "principled"] },
      { id: "porfiry", name: "Porfiry Petrovich", role: "Investigating magistrate", description: "Porfiry investigates the pawnbroker murders through psychological pressure rather than direct accusation. He understands Raskolnikov's intellectual vanity and uses ambiguity to unsettle him.", traits: ["subtle", "observant", "patient", "psychologically astute"] },
      { id: "svidrigailov", name: "Arkady Ivanovich Svidrigailov", role: "Dunya's former employer and Raskolnikov's double", description: "Svidrigailov is wealthy, libertine, and morally exhausted. His obsessions with Dunya and his final suicide form a dark mirror to Raskolnikov's spiritual crisis.", traits: ["decadent", "manipulative", "haunted", "fatalistic"] },
      { id: "luzhin", name: "Pyotr Petrovich Luzhin", role: "Dunya's calculating suitor", description: "Luzhin wants a dependent wife and dresses self-interest as respectable morality. His attempt to frame Sonya exposes his vanity and cruelty.", traits: ["self-serving", "vain", "legalistic", "calculating"] },
      { id: "marmeladov", name: "Semyon Zakharovich Marmeladov", role: "Sonya's father", description: "Marmeladov is a disgraced clerk whose alcoholism ruins his family. His tavern confession introduces the novel's language of degradation, pity, and impossible forgiveness.", traits: ["self-accusing", "eloquent", "weak", "tragic"] },
      { id: "katerina", name: "Katerina Ivanovna Marmeladova", role: "Marmeladov's consumptive wife", description: "Katerina Ivanovna clings to rank, manners, and wounded dignity while poverty destroys her household. Her public breakdown after Marmeladov's death is one of the novel's harshest images of social humiliation.", traits: ["proud", "desperate", "theatrical", "ill"] },
      { id: "alyona", name: "Alyona Ivanovna", role: "Pawnbroker and murder victim", description: "Alyona is the old pawnbroker whom Raskolnikov targets as a supposedly harmful obstacle. Her actual humanity is overshadowed by the abstract function Raskolnikov assigns to her.", traits: ["miserly", "vulnerable", "instrumentalized"] },
      { id: "lizaveta", name: "Lizaveta Ivanovna", role: "Alyona's half-sister and innocent victim", description: "Lizaveta is gentle and submissive. Her unexpected murder destroys any remaining illusion that Raskolnikov's crime can be contained by theory.", traits: ["meek", "innocent", "defenseless"] }
    ],
    places: [
      { id: "petersburg", name: "Saint Petersburg", description: "The oppressive city of alleys, garrets, taverns, police offices, bridges, and overcrowded rooms.", significance: "The city externalizes Raskolnikov's feverish consciousness and the social pressure of poverty." },
      { id: "garret", name: "Raskolnikov's garret", description: "A cramped rented room repeatedly compared to a cupboard or coffin.", significance: "The room's constriction embodies Raskolnikov's isolation, pride, and mental confinement." },
      { id: "pawnbroker-flat", name: "Alyona Ivanovna's apartment", description: "The carefully measured crime scene where Raskolnikov murders Alyona and Lizaveta.", significance: "It is the point where abstract ideology becomes irreversible bloodshed." },
      { id: "police-office", name: "Police office", description: "The bureaucratic setting where Raskolnikov faints after hearing discussion of the murders.", significance: "Ordinary procedure becomes psychological judgment when guilt makes every word incriminating." },
      { id: "haymarket", name: "Haymarket district", description: "A dense marketplace environment associated with chance encounters, overheard speech, and social misery.", significance: "The district supplies the accidental signals that push Raskolnikov toward crime and confession." },
      { id: "sonya-room", name: "Sonya's room", description: "A poor rented room where Sonya receives Raskolnikov's confession and reads the Gospel story of Lazarus.", significance: "The room becomes a spiritual counter-site to the murder room." },
      { id: "siberia", name: "Siberian prison settlement", description: "The epilogue setting where Raskolnikov begins penal servitude and Sonya follows him.", significance: "Siberia reframes punishment as the beginning of possible regeneration rather than merely legal consequence." }
    ],
    plotPoints: [
      { id: "cp-p1", label: "Part I", title: "Theory approaches deed", summary: "Raskolnikov's poverty, his visit to the pawnbroker, Marmeladov's tavern confession, and his mother's letter intensify his resentment. He murders Alyona Ivanovna and Lizaveta with an axe and escapes in panic with little profit.", anchors: ["raskolnikov", "alyona", "lizaveta", "marmeladov", "pawnbroker-flat"] },
      { id: "cp-p2", label: "Part II", title: "Punishment begins before arrest", summary: "Fever and paranoia overtake Raskolnikov. He hides the stolen goods under a stone, insults Luzhin, revisits the crime scene, and helps the dying Marmeladov after the carriage accident.", anchors: ["raskolnikov", "razumikhin", "luzhin", "police-office", "haymarket"] },
      { id: "cp-p3", label: "Part III", title: "Family pressure and Porfiry's method", summary: "Dunya and Pulcheria arrive in Petersburg. Porfiry begins probing Raskolnikov's article about extraordinary people, turning abstract theory into investigative pressure.", anchors: ["raskolnikov", "dunya", "porfiry", "razumikhin"] },
      { id: "cp-p4", label: "Part IV", title: "Sonya and the possibility of resurrection", summary: "Raskolnikov grows closer to Sonya and asks her to read the raising of Lazarus. Luzhin attempts to disgrace Sonya by accusing her of theft, but his plot collapses.", anchors: ["raskolnikov", "sonya", "luzhin", "sonya-room"] },
      { id: "cp-p5", label: "Part V", title: "Confession to Sonya", summary: "Katerina Ivanovna's memorial meal degenerates into humiliation. Raskolnikov confesses the murders to Sonya, who urges him to accept suffering and publicly acknowledge guilt.", anchors: ["raskolnikov", "sonya", "katerina"] },
      { id: "cp-p6", label: "Part VI", title: "Doubles, escape, and surrender", summary: "Svidrigailov tries to force Dunya, releases her when she refuses him, and kills himself. Raskolnikov, unable to live beyond judgment, goes to the police and confesses.", anchors: ["raskolnikov", "svidrigailov", "dunya", "police-office"] },
      { id: "cp-epi", label: "Epilogue", title: "Siberian beginning", summary: "Raskolnikov serves his sentence in Siberia while Sonya remains near him. He does not immediately repent, but an inner thaw begins through love and suffering.", anchors: ["raskolnikov", "sonya", "siberia"] }
    ],
    relationships: [
      { id: "cp-r1", sourceId: "raskolnikov", sourceLabel: "Raskolnikov", sourceType: "character", targetId: "sonya", targetLabel: "Sonya", targetType: "character", relation: "confession and spiritual rescue", explanation: "Sonya receives Raskolnikov's confession and urges him toward public acknowledgment, suffering, and renewal." },
      { id: "cp-r2", sourceId: "raskolnikov", sourceLabel: "Raskolnikov", sourceType: "character", targetId: "porfiry", targetLabel: "Porfiry", targetType: "character", relation: "psychological investigation", explanation: "Porfiry circles Raskolnikov through irony, patience, and pressure rather than immediate arrest." },
      { id: "cp-r3", sourceId: "raskolnikov", sourceLabel: "Raskolnikov", sourceType: "character", targetId: "svidrigailov", targetLabel: "Svidrigailov", targetType: "character", relation: "dark double", explanation: "Svidrigailov embodies a spiritually exhausted version of transgression without repentance." },
      { id: "cp-r4", sourceId: "dunya", sourceLabel: "Dunya", sourceType: "character", targetId: "luzhin", targetLabel: "Luzhin", targetType: "character", relation: "rejected utilitarian bargain", explanation: "Dunya's engagement would trade dependence for security, exposing the coercive logic of respectability." },
      { id: "cp-r5", sourceId: "raskolnikov", sourceLabel: "Raskolnikov", sourceType: "character", targetId: "pawnbroker-flat", targetLabel: "Alyona's apartment", targetType: "place", relation: "crime scene", explanation: "The apartment is where Raskolnikov's theory becomes double murder." },
      { id: "cp-r6", sourceId: "sonya", sourceLabel: "Sonya", sourceType: "character", targetId: "cp-epi", targetLabel: "Siberian beginning", targetType: "plot", relation: "redemptive accompaniment", explanation: "Sonya follows Raskolnikov to Siberia and sustains the possibility of rebirth." }
    ]
  },
  {
    id: "brothers-karamazov",
    slug: "the-brothers-karamazov",
    title: "The Brothers Karamazov",
    shortTitle: "Karamazov",
    originalTitle: "Братья Карамазовы",
    publication: "Serialized 1879–1880; book edition 1880",
    setting: "A provincial Russian town, with strong echoes of Staraya Russa and monastic Russia",
    editorialDeck: "A theological family tragedy where patricide becomes a trial of faith, reason, sensuality, and responsibility.",
    overview: "Dostoevsky's final novel centers on the grotesque father Fyodor Pavlovich Karamazov and his sons Dmitri, Ivan, and Alyosha, with the servant Smerdyakov hovering as an unacknowledged son. A fight over inheritance and desire for Grushenka leads to Fyodor's murder, Dmitri's wrongful conviction, Ivan's breakdown, and Alyosha's attempt to carry compassion into the world.",
    themes: ["faith and doubt", "patricide", "moral responsibility", "sensuality", "innocent suffering", "spiritual fatherhood"],
    structureNote: "Twelve books and an epilogue, moving from family exposition to monastery, rivalry, murder, investigation, trial, and Alyosha's closing address to the boys.",
    characters: [
      { id: "fyodor", name: "Fyodor Pavlovich Karamazov", role: "Father of the Karamazov family and murder victim", description: "Fyodor Pavlovich is vulgar, greedy, lecherous, and theatrically irresponsible. His neglect and corruption make him the center of the family's moral disorder.", traits: ["sensual", "buffoonish", "avaricious", "provocative"] },
      { id: "dmitri", name: "Dmitri Fyodorovich Karamazov", role: "Eldest son; rival to his father", description: "Dmitri is passionate, impulsive, honorable in flashes, and enslaved by appetite. His struggle with Fyodor over money and Grushenka makes him the obvious suspect in the murder he does not commit.", traits: ["sensual", "generous", "violent", "remorseful"] },
      { id: "ivan", name: "Ivan Fyodorovich Karamazov", role: "Middle brother; intellectual skeptic", description: "Ivan is brilliant, proud, and tormented by the suffering of innocents. His arguments against divine order and his influence on Smerdyakov draw him into moral complicity.", traits: ["intellectual", "skeptical", "aloof", "tormented"] },
      { id: "alyosha-k", name: "Alexei Fyodorovich Karamazov", role: "Youngest brother and spiritual mediator", description: "Alyosha is a novice close to Elder Zosima and the novel's active bearer of compassion. He moves between monastery, family, children, and scandal as a figure of listening and reconciliation.", traits: ["compassionate", "faithful", "perceptive", "humble"] },
      { id: "smerdyakov", name: "Pavel Fyodorovich Smerdyakov", role: "Servant and rumored illegitimate son", description: "Smerdyakov is resentful, secretive, and intellectually parasitic. He interprets Ivan's ideas as permission and commits the murder for which Dmitri is condemned.", traits: ["resentful", "calculating", "imitative", "nihilistic"] },
      { id: "zosima", name: "Elder Zosima", role: "Alyosha's spiritual elder", description: "Zosima teaches active love, shared responsibility, and humility. His death and the scandal of his body's corruption test naïve expectations of sanctity.", traits: ["wise", "humble", "pastoral", "compassionate"] },
      { id: "grushenka", name: "Agrafena Alexandrovna Svetlova", role: "Grushenka; desired by Fyodor and Dmitri", description: "Grushenka begins as an object of rivalry but emerges as emotionally complex, wounded, and capable of moral awakening. Her choice of Dmitri transforms his crisis.", traits: ["charismatic", "wounded", "playful", "repentant"] },
      { id: "katerina-k", name: "Katerina Ivanovna Verkhovtseva", role: "Dmitri's former fiancée", description: "Katerina is proud, sacrificial, and emotionally divided between Dmitri and Ivan. Her testimony at trial becomes a decisive act shaped by wounded love and pride.", traits: ["proud", "dramatic", "self-sacrificing", "conflicted"] },
      { id: "ilyusha", name: "Ilyusha Snegiryov", role: "Sick schoolboy", description: "Ilyusha's suffering draws Alyosha into the world of children and culminates in the novel's closing vision of memory, friendship, and moral education.", traits: ["sensitive", "proud", "suffering", "beloved"] },
      { id: "kolya", name: "Kolya Krasotkin", role: "Schoolboy and intellectual admirer of Alyosha", description: "Kolya is precocious, theatrical, and vulnerable beneath his cleverness. Alyosha guides his youthful pride toward loyalty and tenderness.", traits: ["clever", "vain", "loyal", "impressionable"] }
    ],
    places: [
      { id: "skotoprigonyevsk", name: "Provincial town", description: "The unnamed or lightly fictionalized town where the Karamazov household, monastery, taverns, and court intersect.", significance: "Its compressed social world makes private corruption a public spectacle." },
      { id: "monastery", name: "The monastery", description: "The spiritual center associated with Elder Zosima and Alyosha's novice life.", significance: "It frames the novel's counter-argument to pride: active love and shared responsibility." },
      { id: "fyodor-house", name: "Fyodor Pavlovich's house", description: "The disordered Karamazov home where servants, sons, money, lust, and suspicion converge.", significance: "It becomes the murder site and symbolic core of familial corruption." },
      { id: "mokroye", name: "Mokroye", description: "The village inn where Dmitri spends money wildly with Grushenka before his arrest.", significance: "Mokroye dramatizes Dmitri's sensual excess and his turn toward sacrificial love." },
      { id: "courtroom", name: "Courtroom", description: "The public forum of Dmitri's trial.", significance: "Legal narrative replaces moral truth, turning psychology, rhetoric, and public opinion into judgment." },
      { id: "snegiryov-house", name: "Captain Snegiryov's household", description: "The impoverished family home of Ilyusha and his father.", significance: "Its suffering redirects the novel from spectacular crime to the moral education of children." }
    ],
    plotPoints: [
      { id: "bk-b1", label: "Books I–II", title: "Family scandal before Zosima", summary: "The narrator introduces the Karamazov family and its disordered history. A meeting at the monastery meant to address Dmitri's inheritance quarrel collapses into humiliation and accusation.", anchors: ["fyodor", "dmitri", "ivan", "alyosha-k", "monastery"] },
      { id: "bk-b3", label: "Books III–IV", title: "Sensual rivalry and wounded children", summary: "Dmitri's rivalry with Fyodor over Grushenka intensifies. Alyosha encounters Captain Snegiryov's family and Ilyusha, expanding the novel's focus from adult scandal to children's suffering.", anchors: ["dmitri", "grushenka", "fyodor", "ilyusha", "snegiryov-house"] },
      { id: "bk-b5", label: "Book V", title: "Rebellion and the Grand Inquisitor", summary: "Ivan tells Alyosha of his refusal to accept a world built on innocent suffering and recites the Grand Inquisitor poem, posing freedom against security and institutional power.", anchors: ["ivan", "alyosha-k"] },
      { id: "bk-b6", label: "Book VI", title: "Zosima's teaching and death", summary: "Zosima's life and teaching emphasize active love and universal responsibility. After his death, expectations of miraculous sanctity are shaken by the odor of corruption.", anchors: ["zosima", "alyosha-k", "monastery"] },
      { id: "bk-b7", label: "Books VII–VIII", title: "Crisis, Grushenka, and the night of murder", summary: "Alyosha experiences spiritual renewal. Dmitri desperately seeks money, tracks Grushenka to Mokroye, and is arrested after Fyodor Pavlovich is found murdered.", anchors: ["dmitri", "grushenka", "fyodor-house", "mokroye"] },
      { id: "bk-b9", label: "Books IX–XI", title: "Investigation and Ivan's collapse", summary: "The authorities build a case against Dmitri. Ivan's conversations with Smerdyakov reveal the true murderer and drive Ivan toward hallucination and breakdown.", anchors: ["dmitri", "ivan", "smerdyakov"] },
      { id: "bk-b12", label: "Book XII", title: "Trial and misrecognition", summary: "Dmitri's trial becomes a contest of stories. Despite his innocence of the murder, his violence and passion make him legible as guilty to the court.", anchors: ["dmitri", "katerina-k", "courtroom"] },
      { id: "bk-epi", label: "Epilogue", title: "Memory beside Ilyusha's stone", summary: "Plans form for Dmitri's escape, while Alyosha gathers the boys after Ilyusha's funeral and asks them to preserve a loving memory as a foundation for future goodness.", anchors: ["alyosha-k", "ilyusha", "kolya"] }
    ],
    relationships: [
      { id: "bk-r1", sourceId: "dmitri", sourceLabel: "Dmitri", sourceType: "character", targetId: "fyodor", targetLabel: "Fyodor Pavlovich", targetType: "character", relation: "inheritance and erotic rivalry", explanation: "Their conflict over money and Grushenka makes Dmitri appear morally and legally guilty of patricide." },
      { id: "bk-r2", sourceId: "ivan", sourceLabel: "Ivan", sourceType: "character", targetId: "smerdyakov", targetLabel: "Smerdyakov", targetType: "character", relation: "idea and deed", explanation: "Smerdyakov treats Ivan's abstract rebellion as moral permission for murder." },
      { id: "bk-r3", sourceId: "alyosha-k", sourceLabel: "Alyosha", sourceType: "character", targetId: "zosima", targetLabel: "Zosima", targetType: "character", relation: "spiritual apprenticeship", explanation: "Zosima sends Alyosha into the world to practice active love rather than remain enclosed in the monastery." },
      { id: "bk-r4", sourceId: "dmitri", sourceLabel: "Dmitri", sourceType: "character", targetId: "grushenka", targetLabel: "Grushenka", targetType: "character", relation: "passion transformed", explanation: "Dmitri's desire for Grushenka becomes the occasion for remorse, generosity, and longing for renewal." },
      { id: "bk-r5", sourceId: "fyodor-house", sourceLabel: "Fyodor's house", sourceType: "place", targetId: "bk-b7", targetLabel: "Night of murder", targetType: "plot", relation: "murder site", explanation: "The house concentrates money, lust, servants, family hatred, and the act of patricide." },
      { id: "bk-r6", sourceId: "ilyusha", sourceLabel: "Ilyusha", sourceType: "character", targetId: "bk-epi", targetLabel: "Alyosha's closing address", targetType: "plot", relation: "memory as moral seed", explanation: "Ilyusha's death becomes the basis for Alyosha's appeal to shared memory and future goodness." }
    ]
  },
  {
    id: "demons",
    slug: "demons",
    title: "Demons",
    shortTitle: "Demons",
    originalTitle: "Бесы",
    publication: "Serialized 1871–1872; first book edition 1873",
    setting: "A provincial Russian town drawn into ideological and social disorder",
    editorialDeck: "A political and spiritual catastrophe in which imported ideas, vanity, and conspiracy possess a town.",
    overview: "Demons, also translated as The Devils or The Possessed, follows a provincial society destabilized by the return of Nikolai Stavrogin and the revolutionary manipulations of Pyotr Stepanovich Verkhovensky. The novel fuses satire, conspiracy, psychological drama, and tragedy as ideological possession turns into arson, murder, suicide, and social collapse.",
    themes: ["nihilism", "political conspiracy", "spiritual emptiness", "charisma and domination", "generational responsibility", "social contagion"],
    structureNote: "Three parts and a suppressed/confessional chapter tradition, organized around returning figures, conspiratorial escalation, public scandal, murder, and aftermath.",
    characters: [
      { id: "stavrogin", name: "Nikolai Vsevolodovich Stavrogin", role: "Charismatic aristocrat and moral center of emptiness", description: "Stavrogin exerts extraordinary influence over others while remaining spiritually vacant and self-divided. His hidden crimes and refusal of redemption dominate the novel's moral atmosphere.", traits: ["charismatic", "cold", "self-destructive", "enigmatic"] },
      { id: "pyotr", name: "Pyotr Stepanovich Verkhovensky", role: "Revolutionary conspirator", description: "Pyotr is manipulative, energetic, and opportunistic. He tries to organize a revolutionary cell around Stavrogin's prestige and turns ideological theater into murder.", traits: ["manipulative", "restless", "cynical", "strategic"] },
      { id: "stepan", name: "Stepan Trofimovich Verkhovensky", role: "Liberal idealist of the 1840s", description: "Stepan is refined, vain, dependent on Varvara, and partly comic. The novel presents his generation's aesthetic liberalism as an unwitting parent of later destructive radicalism.", traits: ["eloquent", "vain", "sentimental", "dependent"] },
      { id: "varvara", name: "Varvara Petrovna Stavrogina", role: "Wealthy patron and Stavrogin's mother", description: "Varvara is proud, commanding, and socially powerful. Her patronage of Stepan and anxiety over Stavrogin structure much of the town's social drama.", traits: ["imperious", "protective", "proud", "authoritative"] },
      { id: "shatov", name: "Ivan Pavlovich Shatov", role: "Former radical and Russian spiritual nationalist", description: "Shatov once belonged to revolutionary circles but rejects them in favor of faith in the Russian people. His desire to leave the conspiracy makes him Pyotr's chosen victim.", traits: ["earnest", "anguished", "principled", "vulnerable"] },
      { id: "kirillov", name: "Alexei Nilych Kirillov", role: "Engineer and philosophical suicide", description: "Kirillov believes that deliberate suicide can prove human freedom from God. Pyotr exploits this metaphysical obsession for the conspiracy's practical cover-up.", traits: ["intense", "metaphysical", "solitary", "absolute"] },
      { id: "liza", name: "Lizaveta Nikolaevna Tushina", role: "Liza; young woman drawn to Stavrogin", description: "Liza is proud, passionate, and fatally attracted to Stavrogin. Her death after the fire and scandal marks the human cost of Stavrogin's destructive influence.", traits: ["proud", "passionate", "impulsive", "doomed"] },
      { id: "maryal", name: "Marya Timofeyevna Lebyadkina", role: "The lame woman secretly married to Stavrogin", description: "Marya Timofeyevna is vulnerable, visionary, and socially marginalized. Her secret marriage to Stavrogin and subsequent murder expose the hidden violence beneath aristocratic mystery.", traits: ["vulnerable", "mystical", "innocent", "marginalized"] },
      { id: "lebyadkin", name: "Captain Lebyadkin", role: "Marya's brother", description: "Lebyadkin is ridiculous, drunken, and opportunistic, but his connection to Stavrogin's secret makes him dangerous to others.", traits: ["comic", "drunken", "grasping", "exposed"] },
      { id: "anton", name: "Anton Lavrentyevich G—v", role: "Narrator and local chronicler", description: "Anton is a civil servant and confidant of Stepan who records the town's scandals, rumors, and catastrophes with irony and partial knowledge.", traits: ["observant", "ironic", "sensible", "limited"] }
    ],
    places: [
      { id: "provincial-town", name: "The provincial town", description: "A socially dense town where gossip, ideology, official incompetence, and private resentments circulate rapidly.", significance: "The town becomes the organism that political and moral demons infect." },
      { id: "varvara-estate", name: "Varvara Petrovna's estate", description: "The aristocratic household that shelters Stepan and frames Stavrogin's return.", significance: "It links the old liberal generation, aristocratic authority, and the incoming revolutionary generation." },
      { id: "shatov-house", name: "Shatov's lodging", description: "A humble domestic space where Shatov awaits the return of his wife and the birth of a child.", significance: "It briefly offers family renewal before the conspiracy destroys him." },
      { id: "skvoreshniki", name: "Skvoreshniki", description: "Stavrogin's estate and a site of hidden histories and confrontations.", significance: "The estate embodies aristocratic secrecy and Stavrogin's capacity to dominate from absence." },
      { id: "fete", name: "The literary fête and ball", description: "A public charity event that degenerates into farce, scandal, and disorder.", significance: "The fête displays the collapse of civic forms under vanity, incompetence, and provocation." },
      { id: "murder-site", name: "The site of Shatov's murder", description: "A remote location used by Pyotr's group to execute Shatov and bind the conspirators by guilt.", significance: "The site transforms ideology from talk into irreversible collective crime." }
    ],
    plotPoints: [
      { id: "dm-p1", label: "Part I", title: "Return of hidden forces", summary: "The narrator introduces Stepan, Varvara, and the town's ideological atmosphere. Stavrogin returns, rumors multiply, and old social forms begin to crack under scandal and fascination.", anchors: ["stepan", "varvara", "stavrogin", "provincial-town"] },
      { id: "dm-p2a", label: "Part II", title: "Pyotr's conspiracy takes shape", summary: "Pyotr Verkhovensky arrives as an organizer, manipulates grievances, and tries to make Stavrogin the symbolic leader of a revolutionary movement.", anchors: ["pyotr", "stavrogin", "provincial-town"] },
      { id: "dm-p2b", label: "Part II", title: "Confessions and ideological absolutes", summary: "Shatov rejects revolutionary nihilism, Kirillov elaborates his theory of suicide as freedom, and Stavrogin's secret moral history presses toward revelation.", anchors: ["shatov", "kirillov", "stavrogin"] },
      { id: "dm-p2c", label: "Part II", title: "Public fête collapses", summary: "The literary fête and ball meant to display civic culture descend into embarrassment, provocation, and disorder, preparing the town for catastrophe.", anchors: ["fete", "varvara", "pyotr"] },
      { id: "dm-p3a", label: "Part III", title: "Fire and the Lebyadkin murders", summary: "Arson and murder erupt. Marya Timofeyevna and Captain Lebyadkin are killed, and Liza's association with Stavrogin leads to her death in the crowd's violence.", anchors: ["maryal", "lebyadkin", "liza", "stavrogin"] },
      { id: "dm-p3b", label: "Part III", title: "Shatov is sacrificed", summary: "Pyotr convinces the cell that Shatov will betray them. They murder him, using collective guilt to bind the conspirators together.", anchors: ["pyotr", "shatov", "murder-site"] },
      { id: "dm-p3c", label: "Part III", title: "Kirillov's suicide and collapse of the plot", summary: "Kirillov kills himself according to his philosophy, while Pyotr tries to use the death as cover. The conspiracy unravels into flight, confession, and exposure.", anchors: ["kirillov", "pyotr"] },
      { id: "dm-end", label: "Conclusion", title: "Stavrogin's end and Stepan's late awakening", summary: "Stepan dies after a late spiritual turn, and Stavrogin ultimately hangs himself. The town is left to reckon with the ruin caused by ideas without moral ground.", anchors: ["stepan", "stavrogin", "varvara"] }
    ],
    relationships: [
      { id: "dm-r1", sourceId: "pyotr", sourceLabel: "Pyotr Verkhovensky", sourceType: "character", targetId: "stavrogin", targetLabel: "Stavrogin", targetType: "character", relation: "political idol-making", explanation: "Pyotr wants Stavrogin's charisma to legitimize and magnetize revolutionary conspiracy." },
      { id: "dm-r2", sourceId: "stepan", sourceLabel: "Stepan Verkhovensky", sourceType: "character", targetId: "pyotr", targetLabel: "Pyotr Verkhovensky", targetType: "character", relation: "generational consequence", explanation: "The father represents aesthetic liberal idealism; the son converts rootless ideas into ruthless organization." },
      { id: "dm-r3", sourceId: "stavrogin", sourceLabel: "Stavrogin", sourceType: "character", targetId: "shatov", targetLabel: "Shatov", targetType: "character", relation: "former influence and spiritual argument", explanation: "Shatov's beliefs are partly shaped by Stavrogin, making Stavrogin's emptiness all the more devastating." },
      { id: "dm-r4", sourceId: "pyotr", sourceLabel: "Pyotr Verkhovensky", sourceType: "character", targetId: "shatov", targetLabel: "Shatov", targetType: "character", relation: "conspiratorial scapegoat", explanation: "Pyotr has Shatov murdered to discipline the cell and prevent defection." },
      { id: "dm-r5", sourceId: "kirillov", sourceLabel: "Kirillov", sourceType: "character", targetId: "dm-p3c", targetLabel: "Kirillov's suicide", targetType: "plot", relation: "philosophy enacted", explanation: "Kirillov's suicide translates metaphysical theory into an event Pyotr attempts to exploit." },
      { id: "dm-r6", sourceId: "fete", sourceLabel: "Literary fête", sourceType: "place", targetId: "dm-p2c", targetLabel: "Public fête collapses", targetType: "plot", relation: "civic breakdown", explanation: "The failed fête reveals how easily public culture gives way to ridicule, manipulation, and disorder." }
    ]
  }
];

export const literaryLibrary: { authors: AuthorEntry[]; futureExpansionTargets: string[] } = {
  authors: [
    {
      id: "fyodor-dostoevsky",
      name: "Fyodor Dostoevsky",
      displayName: "Fyodor Mikhailovich Dostoevsky",
      years: "1821–1881",
      description: "Russian novelist whose mature fiction combines psychological extremity, spiritual argument, social crisis, and dramatic polyphony.",
      books: dosto.map((book) => ({ ...book, authorId: "fyodor-dostoevsky", authorName: "Fyodor Dostoevsky" }))
    }
  ],
  futureExpansionTargets: ["Cormac McCarthy", "Gene Wolfe"]
};

export function getAllBooks(): BookEntry[] {
  return literaryLibrary.authors.flatMap((author) => author.books);
}

export function getBookBySlug(slug: string): BookEntry | undefined {
  return getAllBooks().find((book) => book.slug === slug);
}

function normalized(value: string): string {
  return value.toLowerCase().normalize("NFKD");
}

function includesQuery(fields: string[], query: string): boolean {
  const q = normalized(query.trim());
  if (!q) return false;
  return fields.some((field) => normalized(field).includes(q));
}

export function searchLibrary(query: string): SearchResult[] {
  const q = query.trim();
  if (q.length < 2) return [];
  const results: SearchResult[] = [];

  for (const book of getAllBooks()) {
    for (const character of book.characters) {
      if (includesQuery([character.name, character.role, character.description, character.traits.join(" ")], q)) {
        results.push({
          id: `${book.slug}:characters:${character.id}`,
          bookSlug: book.slug,
          bookTitle: book.title,
          authorName: book.authorName,
          category: "characters",
          title: character.name,
          excerpt: `${character.role}. ${character.description}`,
          href: `/books/${book.slug}#characters`
        });
      }
    }
    for (const place of book.places) {
      if (includesQuery([place.name, place.description, place.significance], q)) {
        results.push({
          id: `${book.slug}:places:${place.id}`,
          bookSlug: book.slug,
          bookTitle: book.title,
          authorName: book.authorName,
          category: "places",
          title: place.name,
          excerpt: `${place.description} ${place.significance}`,
          href: `/books/${book.slug}#places`
        });
      }
    }
    for (const plot of book.plotPoints) {
      if (includesQuery([plot.label, plot.title, plot.summary, plot.anchors.join(" ")], q)) {
        results.push({
          id: `${book.slug}:plotPoints:${plot.id}`,
          bookSlug: book.slug,
          bookTitle: book.title,
          authorName: book.authorName,
          category: "plotPoints",
          title: `${plot.label}: ${plot.title}`,
          excerpt: plot.summary,
          href: `/books/${book.slug}#plot`
        });
      }
    }
  }

  return results.slice(0, 50);
}
''')

write('server/routers.ts', r'''
import { COOKIE_NAME } from "@shared/const";
import { getAllBooks, getBookBySlug, literaryLibrary, searchLibrary } from "@shared/literaryData";
import { TRPCError } from "@trpc/server";
import { z } from "zod";
import { getSessionCookieOptions } from "./_core/cookies";
import { systemRouter } from "./_core/systemRouter";
import { publicProcedure, router } from "./_core/trpc";

export const appRouter = router({
  system: systemRouter,
  auth: router({
    me: publicProcedure.query(opts => opts.ctx.user),
    logout: publicProcedure.mutation(({ ctx }) => {
      const cookieOptions = getSessionCookieOptions(ctx.req);
      ctx.res.clearCookie(COOKIE_NAME, { ...cookieOptions, maxAge: -1 });
      return {
        success: true,
      } as const;
    }),
  }),
  literature: router({
    library: publicProcedure.query(() => literaryLibrary),
    books: publicProcedure.query(() =>
      getAllBooks().map((book) => ({
        id: book.id,
        slug: book.slug,
        title: book.title,
        shortTitle: book.shortTitle,
        authorId: book.authorId,
        authorName: book.authorName,
        originalTitle: book.originalTitle,
        publication: book.publication,
        setting: book.setting,
        editorialDeck: book.editorialDeck,
        overview: book.overview,
        themes: book.themes,
        counts: {
          characters: book.characters.length,
          places: book.places.length,
          plotPoints: book.plotPoints.length,
          relationships: book.relationships.length,
        },
      }))
    ),
    book: publicProcedure
      .input(z.object({ slug: z.string().min(1) }))
      .query(({ input }) => {
        const book = getBookBySlug(input.slug);
        if (!book) {
          throw new TRPCError({ code: "NOT_FOUND", message: "Book not found" });
        }
        return book;
      }),
    relationships: publicProcedure
      .input(z.object({ slug: z.string().min(1) }))
      .query(({ input }) => {
        const book = getBookBySlug(input.slug);
        if (!book) {
          throw new TRPCError({ code: "NOT_FOUND", message: "Book not found" });
        }
        return book.relationships;
      }),
    search: publicProcedure
      .input(z.object({ query: z.string().max(120).default("") }))
      .query(({ input }) => searchLibrary(input.query)),
  }),
});

export type AppRouter = typeof appRouter;
''')

write('client/src/App.tsx', r'''
import { Toaster } from "@/components/ui/sonner";
import { TooltipProvider } from "@/components/ui/tooltip";
import NotFound from "@/pages/NotFound";
import { Route, Switch } from "wouter";
import ErrorBoundary from "./components/ErrorBoundary";
import { ThemeProvider } from "./contexts/ThemeContext";
import BookGuide from "./pages/BookGuide";
import Home from "./pages/Home";
import SearchPage from "./pages/SearchPage";

function Router() {
  return (
    <Switch>
      <Route path="/" component={Home} />
      <Route path="/books/:slug">
        {(params) => <BookGuide slug={params.slug} />}
      </Route>
      <Route path="/search" component={SearchPage} />
      <Route path="/404" component={NotFound} />
      <Route component={NotFound} />
    </Switch>
  );
}

function App() {
  return (
    <ErrorBoundary>
      <ThemeProvider defaultTheme="light">
        <TooltipProvider>
          <Toaster />
          <Router />
        </TooltipProvider>
      </ThemeProvider>
    </ErrorBoundary>
  );
}

export default App;
''')

write('client/src/components/LiteraryLayout.tsx', r'''
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { trpc } from "@/lib/trpc";
import { BookOpen, Search } from "lucide-react";
import { FormEvent, ReactNode, useState } from "react";
import { Link, useLocation } from "wouter";

type LiteraryLayoutProps = {
  children: ReactNode;
};

export default function LiteraryLayout({ children }: LiteraryLayoutProps) {
  const { data: books = [] } = trpc.literature.books.useQuery();
  const [location, navigate] = useLocation();
  const [query, setQuery] = useState("");

  function submitSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = query.trim();
    if (trimmed.length > 0) {
      navigate(`/search?q=${encodeURIComponent(trimmed)}`);
    }
  }

  return (
    <div className="min-h-screen bg-[var(--paper)] text-[var(--ink)]">
      <header className="sticky top-0 z-30 border-b border-[var(--line)] bg-[color-mix(in_srgb,var(--paper)_92%,white)]/95 backdrop-blur">
        <div className="container flex flex-col gap-4 py-4 lg:flex-row lg:items-center lg:justify-between">
          <Link href="/" className="group inline-flex items-center gap-3 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--accent)]">
            <span className="flex h-12 w-12 items-center justify-center rounded-full border border-[var(--ink)] bg-[var(--paper-strong)] text-[var(--ink)]">
              <BookOpen aria-hidden="true" className="h-6 w-6" />
            </span>
            <span className="leading-none">
              <span className="block text-[0.72rem] font-semibold uppercase tracking-[0.34em] text-[var(--muted)]">Great Fiction</span>
              <span className="font-display text-2xl font-black tracking-[-0.04em]">Reference Atlas</span>
            </span>
          </Link>

          <nav aria-label="Book title navigation" className="flex flex-wrap gap-2 lg:justify-center">
            {books.map((book) => {
              const href = `/books/${book.slug}`;
              const active = location === href;
              return (
                <Link
                  key={book.slug}
                  href={href}
                  className={`nav-title-link ${active ? "nav-title-link-active" : ""}`}
                >
                  {book.title}
                </Link>
              );
            })}
          </nav>

          <form onSubmit={submitSearch} className="flex w-full gap-2 lg:max-w-sm" role="search" aria-label="Search all literary content">
            <Input
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Search characters, places, plot..."
              className="h-12 rounded-full border-[var(--line)] bg-white/70 text-lg"
            />
            <Button type="submit" className="h-12 rounded-full bg-[var(--ink)] px-5 text-[var(--paper)] hover:bg-[var(--accent)]">
              <Search className="h-5 w-5" aria-hidden="true" />
              <span className="sr-only">Search</span>
            </Button>
          </form>
        </div>
      </header>
      {children}
    </div>
  );
}
''')

write('client/src/pages/Home.tsx', r'''
import LiteraryLayout from "@/components/LiteraryLayout";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { trpc } from "@/lib/trpc";
import { ArrowRight, Database, GitBranch, LibraryBig, Search } from "lucide-react";
import { Link } from "wouter";

export default function Home() {
  const { data: books = [], isLoading } = trpc.literature.books.useQuery();
  const { data: library } = trpc.literature.library.useQuery();

  return (
    <LiteraryLayout>
      <main>
        <section className="container grid min-h-[78vh] gap-10 py-14 lg:grid-cols-[1.15fr_0.85fr] lg:items-end lg:py-24">
          <div className="max-w-5xl">
            <p className="overline mb-8">Dostoevsky launch edition · reusable author-scoped framework</p>
            <h1 className="font-display text-[clamp(4.8rem,15vw,15.5rem)] font-black uppercase leading-[0.78] tracking-[-0.09em] text-[var(--ink)]">
              Read the<br />Novel's<br />Hidden Map
            </h1>
            <div className="mt-10 grid gap-6 border-t border-[var(--line)] pt-8 md:grid-cols-[1fr_1.2fr]">
              <p className="font-serif text-3xl leading-snug text-[var(--ink)]">
                A bright, large-type guide to characters, places, plot movements, and relationships in major fiction.
              </p>
              <p className="text-xl leading-9 text-[var(--muted)]">
                Begin with three Dostoevsky novels, then extend the same hierarchy to Cormac McCarthy, Gene Wolfe, and other authors without changing the structure. The top navigation stays book-title-first; the data remains author → books → content underneath.
              </p>
            </div>
            <div className="mt-10 flex flex-wrap gap-4">
              {books[0] && (
                <Button asChild size="lg" className="rounded-full bg-[var(--ink)] px-8 py-7 text-lg text-[var(--paper)] hover:bg-[var(--accent)]">
                  <Link href={`/books/${books[0].slug}`}>Start with {books[0].title}<ArrowRight className="ml-2 h-5 w-5" /></Link>
                </Button>
              )}
              <Button asChild variant="outline" size="lg" className="rounded-full border-[var(--ink)] bg-transparent px-8 py-7 text-lg">
                <Link href="/search"><Search className="mr-2 h-5 w-5" />Search the atlas</Link>
              </Button>
            </div>
          </div>

          <aside className="editorial-panel lg:mb-10">
            <p className="overline">Framework</p>
            <div className="mt-8 space-y-8">
              <div>
                <p className="stat-number">3</p>
                <p className="text-xl text-[var(--muted)]">launch novels with linked guides</p>
              </div>
              <div className="grid grid-cols-2 gap-4 border-y border-[var(--line)] py-6">
                <MiniMetric icon={<LibraryBig />} label="Book-first browsing" />
                <MiniMetric icon={<Database />} label="Modular data layer" />
                <MiniMetric icon={<GitBranch />} label="Relationship index" />
                <MiniMetric icon={<Search />} label="Full-text search" />
              </div>
              <div>
                <p className="overline mb-3">Future expansion targets</p>
                <div className="flex flex-wrap gap-2">
                  {library?.futureExpansionTargets.map((target) => (
                    <Badge key={target} variant="outline" className="rounded-full border-[var(--line)] px-4 py-2 text-base text-[var(--muted)]">{target}</Badge>
                  ))}
                </div>
              </div>
            </div>
          </aside>
        </section>

        <section className="border-y border-[var(--line)] bg-[var(--paper-strong)] py-16">
          <div className="container">
            <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
              <div>
                <p className="overline mb-3">Book title primary navigation</p>
                <h2 className="section-heading">The Dostoevsky shelf</h2>
              </div>
              <p className="max-w-2xl text-xl leading-8 text-[var(--muted)]">
                Each card exposes the same pluggable schema: characters, places, plot points, and relationship records. New authors add books to the shelf without reshaping the interface.
              </p>
            </div>

            <div className="mt-10 grid gap-6 lg:grid-cols-3">
              {isLoading
                ? [0, 1, 2].map((item) => <Skeleton key={item} className="h-96 rounded-[2rem] bg-white/50" />)
                : books.map((book, index) => (
                    <Link key={book.slug} href={`/books/${book.slug}`} className="book-card group">
                      <CardContent className="flex h-full flex-col p-8">
                        <div className="mb-12 flex items-center justify-between border-b border-[var(--line)] pb-5">
                          <span className="overline">0{index + 1}</span>
                          <span className="overline">{book.authorName}</span>
                        </div>
                        <h3 className="font-display text-5xl font-black leading-none tracking-[-0.05em] text-[var(--ink)]">{book.title}</h3>
                        <p className="mt-6 text-xl leading-8 text-[var(--muted)]">{book.editorialDeck}</p>
                        <div className="mt-auto grid grid-cols-2 gap-3 pt-10 text-base text-[var(--muted)]">
                          <span>{book.counts.characters} characters</span>
                          <span>{book.counts.places} places</span>
                          <span>{book.counts.plotPoints} plot points</span>
                          <span>{book.counts.relationships} relationships</span>
                        </div>
                      </CardContent>
                    </Link>
                  ))}
            </div>
          </div>
        </section>
      </main>
    </LiteraryLayout>
  );
}

function MiniMetric({ icon, label }: { icon: React.ReactNode; label: string }) {
  return (
    <div className="flex items-start gap-3 text-[var(--ink)]">
      <span className="mt-1 [&_svg]:h-5 [&_svg]:w-5">{icon}</span>
      <span className="text-lg leading-7">{label}</span>
    </div>
  );
}
''')

write('client/src/pages/BookGuide.tsx', r'''
import LiteraryLayout from "@/components/LiteraryLayout";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { trpc } from "@/lib/trpc";
import { ArrowRight, BookMarked, GitBranch, MapPin, UsersRound } from "lucide-react";
import { Link } from "wouter";

export default function BookGuide({ slug }: { slug: string }) {
  const { data: book, isLoading, error } = trpc.literature.book.useQuery({ slug });

  if (isLoading) {
    return (
      <LiteraryLayout>
        <main className="container py-16">
          <Skeleton className="h-24 max-w-4xl rounded-3xl bg-white/60" />
          <Skeleton className="mt-8 h-96 rounded-[2rem] bg-white/60" />
        </main>
      </LiteraryLayout>
    );
  }

  if (error || !book) {
    return (
      <LiteraryLayout>
        <main className="container py-24">
          <p className="overline mb-4">Missing volume</p>
          <h1 className="section-heading">This book is not in the atlas yet.</h1>
          <Link href="/" className="mt-8 inline-flex text-xl underline">Return to the shelf</Link>
        </main>
      </LiteraryLayout>
    );
  }

  return (
    <LiteraryLayout>
      <main>
        <section className="container grid gap-10 py-14 lg:grid-cols-[0.88fr_1.12fr] lg:py-20">
          <aside className="border-r-0 border-[var(--line)] lg:border-r lg:pr-10">
            <p className="overline mb-8">{book.authorName} · {book.publication}</p>
            <h1 className="font-display text-[clamp(4rem,11vw,10rem)] font-black uppercase leading-[0.82] tracking-[-0.08em]">{book.title}</h1>
          </aside>
          <div className="flex flex-col justify-end gap-8">
            <p className="font-serif text-3xl leading-snug text-[var(--ink)]">{book.editorialDeck}</p>
            <p className="text-xl leading-9 text-[var(--muted)]">{book.overview}</p>
            <dl className="grid gap-4 border-y border-[var(--line)] py-6 md:grid-cols-3">
              <Meta label="Original title" value={book.originalTitle} />
              <Meta label="Setting" value={book.setting} />
              <Meta label="Structure" value={book.structureNote} />
            </dl>
            <div className="flex flex-wrap gap-2">
              {book.themes.map((theme) => <Badge key={theme} className="rounded-full bg-[var(--ink)] px-4 py-2 text-base text-[var(--paper)]">{theme}</Badge>)}
            </div>
          </div>
        </section>

        <section className="border-t border-[var(--line)] bg-[var(--paper-strong)] py-12">
          <div className="container">
            <Tabs defaultValue="characters" className="w-full">
              <TabsList className="grid h-auto w-full grid-cols-2 gap-2 rounded-full border border-[var(--line)] bg-white/55 p-2 lg:grid-cols-4">
                <TabsTrigger value="characters" className="rounded-full py-3 text-lg">Characters</TabsTrigger>
                <TabsTrigger value="places" className="rounded-full py-3 text-lg">Places</TabsTrigger>
                <TabsTrigger value="plot" className="rounded-full py-3 text-lg">Plot Points</TabsTrigger>
                <TabsTrigger value="relationships" className="rounded-full py-3 text-lg">Relationships</TabsTrigger>
              </TabsList>

              <TabsContent id="characters" value="characters" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<UsersRound />} label="Character guide" title="Major figures and moral positions" />
                <div className="mt-8 grid gap-5 md:grid-cols-2">
                  {book.characters.map((character) => (
                    <Card key={character.id} className="guide-card">
                      <CardContent className="p-7">
                        <p className="overline mb-3">{character.role}</p>
                        <h3 className="font-display text-4xl font-black tracking-[-0.04em]">{character.name}</h3>
                        <p className="mt-4 text-xl leading-8 text-[var(--muted)]">{character.description}</p>
                        <div className="mt-5 flex flex-wrap gap-2">
                          {character.traits.map((trait) => <Badge key={trait} variant="outline" className="rounded-full border-[var(--line)] px-3 py-1 text-sm">{trait}</Badge>)}
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>

              <TabsContent id="places" value="places" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<MapPin />} label="Places guide" title="Locations as narrative pressure" />
                <div className="mt-8 grid gap-5 lg:grid-cols-3">
                  {book.places.map((place) => (
                    <Card key={place.id} className="guide-card">
                      <CardContent className="p-7">
                        <h3 className="font-display text-4xl font-black tracking-[-0.04em]">{place.name}</h3>
                        <p className="mt-4 text-xl leading-8 text-[var(--muted)]">{place.description}</p>
                        <p className="mt-5 border-t border-[var(--line)] pt-5 text-lg leading-7"><strong>Significance:</strong> {place.significance}</p>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>

              <TabsContent id="plot" value="plot" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<BookMarked />} label="Plot points guide" title="A section-by-section reading path" />
                <div className="mt-8 space-y-5">
                  {book.plotPoints.map((point) => (
                    <Card key={point.id} className="guide-card overflow-hidden">
                      <CardContent className="grid gap-6 p-0 lg:grid-cols-[220px_1fr]">
                        <div className="border-b border-[var(--line)] bg-white/60 p-7 lg:border-b-0 lg:border-r">
                          <p className="overline">{point.label}</p>
                          <h3 className="mt-4 font-display text-4xl font-black tracking-[-0.04em]">{point.title}</h3>
                        </div>
                        <div className="p-7">
                          <p className="text-xl leading-9 text-[var(--muted)]">{point.summary}</p>
                          <div className="mt-5 flex flex-wrap gap-2">
                            {point.anchors.slice(0, 5).map((anchor) => <Badge key={anchor} variant="outline" className="rounded-full border-[var(--line)] px-3 py-1 text-sm">{anchor}</Badge>)}
                          </div>
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>

              <TabsContent id="relationships" value="relationships" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<GitBranch />} label="Relationship index" title="Structured graph of characters, places, and plot" />
                <div className="mt-8 grid gap-6 lg:grid-cols-[0.8fr_1.2fr]">
                  <div className="relationship-map" aria-label="Visual relationship graph">
                    {book.relationships.map((relationship, index) => (
                      <div key={relationship.id} className="relationship-node" style={{ marginLeft: `${(index % 3) * 1.4}rem` }}>
                        <span>{relationship.sourceLabel}</span>
                        <ArrowRight className="h-5 w-5" aria-hidden="true" />
                        <span>{relationship.targetLabel}</span>
                      </div>
                    ))}
                  </div>
                  <div className="overflow-hidden rounded-[2rem] border border-[var(--line)] bg-white/65">
                    <Table>
                      <TableHeader>
                        <TableRow>
                          <TableHead className="text-base">Source</TableHead>
                          <TableHead className="text-base">Relation</TableHead>
                          <TableHead className="text-base">Target</TableHead>
                          <TableHead className="text-base">Explanation</TableHead>
                        </TableRow>
                      </TableHeader>
                      <TableBody>
                        {book.relationships.map((relationship) => (
                          <TableRow key={relationship.id}>
                            <TableCell className="text-lg font-semibold">{relationship.sourceLabel}</TableCell>
                            <TableCell className="text-lg italic">{relationship.relation}</TableCell>
                            <TableCell className="text-lg font-semibold">{relationship.targetLabel}</TableCell>
                            <TableCell className="text-lg leading-7 text-[var(--muted)]">{relationship.explanation}</TableCell>
                          </TableRow>
                        ))}
                      </TableBody>
                    </Table>
                  </div>
                </div>
              </TabsContent>
            </Tabs>
          </div>
        </section>
      </main>
    </LiteraryLayout>
  );
}

function Meta({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="overline mb-2">{label}</dt>
      <dd className="text-lg leading-7 text-[var(--muted)]">{value}</dd>
    </div>
  );
}

function GuideHeader({ icon, label, title }: { icon: React.ReactNode; label: string; title: string }) {
  return (
    <div className="flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
      <div>
        <p className="overline mb-3 inline-flex items-center gap-2 [&_svg]:h-5 [&_svg]:w-5">{icon}{label}</p>
        <h2 className="section-heading">{title}</h2>
      </div>
    </div>
  );
}
''')

write('client/src/pages/SearchPage.tsx', r'''
import LiteraryLayout from "@/components/LiteraryLayout";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { trpc } from "@/lib/trpc";
import { Search } from "lucide-react";
import { FormEvent, useMemo, useState } from "react";
import { Link, useLocation } from "wouter";

function getInitialQuery(location: string) {
  const queryString = location.split("?")[1] ?? "";
  return new URLSearchParams(queryString).get("q") ?? "";
}

export default function SearchPage() {
  const [location, navigate] = useLocation();
  const initial = useMemo(() => getInitialQuery(location), [location]);
  const [query, setQuery] = useState(initial);
  const { data: results = [], isFetching } = trpc.literature.search.useQuery({ query: initial }, { enabled: initial.trim().length >= 2 });

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    navigate(`/search?q=${encodeURIComponent(query.trim())}`);
  }

  return (
    <LiteraryLayout>
      <main className="container py-14 lg:py-20">
        <p className="overline mb-6">Full-text search</p>
        <h1 className="font-display text-[clamp(4rem,12vw,12rem)] font-black uppercase leading-[0.8] tracking-[-0.08em]">Find a thread</h1>
        <p className="mt-8 max-w-3xl text-2xl leading-10 text-[var(--muted)]">
          Search across all character descriptions, place notes, and plot summaries. Results link back to their source book and category.
        </p>

        <form onSubmit={submit} className="mt-10 flex max-w-4xl flex-col gap-3 rounded-full border border-[var(--line)] bg-white/70 p-2 md:flex-row" role="search">
          <Input value={query} onChange={(event) => setQuery(event.target.value)} className="h-14 rounded-full border-0 bg-transparent px-6 text-2xl shadow-none focus-visible:ring-0" placeholder="Try Sonya, monastery, nihilism, Siberia..." />
          <Button type="submit" className="h-14 rounded-full bg-[var(--ink)] px-8 text-lg text-[var(--paper)] hover:bg-[var(--accent)]"><Search className="mr-2 h-5 w-5" />Search</Button>
        </form>

        <section className="mt-12">
          <div className="mb-6 flex items-center justify-between border-b border-[var(--line)] pb-4">
            <h2 className="font-display text-4xl font-black tracking-[-0.04em]">{initial ? `Results for “${initial}”` : "Search the atlas"}</h2>
            {initial && <span className="overline">{isFetching ? "Searching" : `${results.length} matches`}</span>}
          </div>

          {initial.trim().length > 0 && initial.trim().length < 2 ? (
            <p className="text-xl text-[var(--muted)]">Use at least two characters to search the literary data.</p>
          ) : results.length === 0 && initial.trim().length >= 2 && !isFetching ? (
            <p className="text-xl text-[var(--muted)]">No matches yet. Try a character name, place, theme, or plot event.</p>
          ) : (
            <div className="grid gap-5">
              {results.map((result) => (
                <Link key={result.id} href={result.href}>
                  <Card className="guide-card transition hover:-translate-y-1 hover:shadow-[0_22px_70px_rgba(45,33,23,0.10)]">
                    <CardContent className="p-7">
                      <div className="mb-4 flex flex-wrap items-center gap-3">
                        <Badge className="rounded-full bg-[var(--ink)] px-3 py-1 text-[var(--paper)]">{result.category}</Badge>
                        <span className="overline">{result.bookTitle} · {result.authorName}</span>
                      </div>
                      <h3 className="font-display text-4xl font-black tracking-[-0.04em]">{result.title}</h3>
                      <p className="mt-3 text-xl leading-8 text-[var(--muted)]">{result.excerpt}</p>
                    </CardContent>
                  </Card>
                </Link>
              ))}
            </div>
          )}
        </section>
      </main>
    </LiteraryLayout>
  );
}
''')

write('client/src/index.css', r'''
@import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,500;6..96,700;6..96,900&family=Libre+Baskerville:wght@400;700&family=Inter:wght@500;600;700;800&display=swap');
@import "tailwindcss";
@import "tw-animate-css";

@custom-variant dark (&:is(.dark *));

@theme inline {
  --font-sans: "Inter", ui-sans-serif, system-ui, sans-serif;
  --font-serif: "Libre Baskerville", Georgia, serif;
  --font-display: "Bodoni Moda", "Didot", "Bodoni 72", Georgia, serif;
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted-bg);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent-bg);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);
  --radius-sm: calc(var(--radius) - 4px);
  --radius-md: calc(var(--radius) - 2px);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) + 4px);
}

:root {
  --paper: #f7f0df;
  --paper-strong: #fff9eb;
  --ink: #24190f;
  --muted: #6f6253;
  --line: #d8cbb8;
  --accent: #8f2f19;
  --background: var(--paper);
  --foreground: var(--ink);
  --card: #fffaf0;
  --card-foreground: var(--ink);
  --popover: #fffaf0;
  --popover-foreground: var(--ink);
  --primary: var(--ink);
  --primary-foreground: var(--paper);
  --secondary: #ede1cd;
  --secondary-foreground: var(--ink);
  --muted-bg: #eadfca;
  --muted-foreground: var(--muted);
  --accent-bg: #f1dfc4;
  --accent-foreground: var(--ink);
  --destructive: #9f2d20;
  --destructive-foreground: #fffaf0;
  --border: var(--line);
  --input: #cdbda7;
  --ring: var(--accent);
  --radius: 1.1rem;
}

* { border-color: var(--border); }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  min-width: 320px;
  min-height: 100vh;
  background:
    linear-gradient(90deg, rgba(36, 25, 15, 0.035) 1px, transparent 1px),
    linear-gradient(180deg, rgba(36, 25, 15, 0.025) 1px, transparent 1px),
    var(--paper);
  background-size: 72px 72px, 72px 72px, auto;
  color: var(--ink);
  font-family: var(--font-serif);
  font-size: 18px;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
}

button, input, select, textarea { font: inherit; }

a { color: inherit; text-decoration: none; }

.container {
  width: min(100% - 2rem, 1440px);
  margin-inline: auto;
}

.font-display { font-family: var(--font-display); }
.font-serif { font-family: var(--font-serif); }

.overline {
  font-family: var(--font-sans);
  font-size: 0.78rem;
  font-weight: 800;
  letter-spacing: 0.28em;
  text-transform: uppercase;
  color: var(--muted);
}

.section-heading {
  font-family: var(--font-display);
  font-size: clamp(3.25rem, 8vw, 7.5rem);
  font-weight: 900;
  letter-spacing: -0.075em;
  line-height: 0.88;
  color: var(--ink);
}

.nav-title-link {
  border: 1px solid var(--line);
  border-radius: 999px;
  padding: 0.72rem 1rem;
  background: rgba(255, 250, 240, 0.58);
  font-family: var(--font-sans);
  font-size: 0.88rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  transition: background 180ms ease, color 180ms ease, transform 180ms ease;
}

.nav-title-link:hover,
.nav-title-link:focus-visible,
.nav-title-link-active {
  background: var(--ink);
  color: var(--paper);
  transform: translateY(-1px);
  outline: none;
}

.editorial-panel {
  border: 1px solid var(--line);
  border-radius: 2.5rem;
  background: rgba(255, 250, 240, 0.64);
  padding: clamp(1.5rem, 4vw, 2.5rem);
  box-shadow: 0 30px 90px rgba(45, 33, 23, 0.08);
}

.stat-number {
  font-family: var(--font-display);
  font-size: clamp(6rem, 13vw, 12rem);
  font-weight: 900;
  letter-spacing: -0.08em;
  line-height: 0.78;
}

.book-card {
  display: block;
  min-height: 30rem;
  border: 1px solid var(--line);
  border-radius: 2.25rem;
  background: rgba(255, 250, 240, 0.78);
  overflow: hidden;
  box-shadow: 0 22px 80px rgba(45, 33, 23, 0.08);
  transition: transform 200ms ease, box-shadow 200ms ease, background 200ms ease;
}

.book-card:hover,
.book-card:focus-visible {
  transform: translateY(-6px);
  background: #fffdf7;
  box-shadow: 0 34px 110px rgba(45, 33, 23, 0.13);
  outline: 2px solid var(--accent);
  outline-offset: 4px;
}

.guide-card {
  border: 1px solid var(--line);
  border-radius: 2rem;
  background: rgba(255, 250, 240, 0.74);
  box-shadow: 0 18px 60px rgba(45, 33, 23, 0.06);
}

.relationship-map {
  min-height: 28rem;
  border: 1px solid var(--line);
  border-radius: 2rem;
  background: radial-gradient(circle at 20% 20%, rgba(143, 47, 25, 0.12), transparent 28%), rgba(255, 250, 240, 0.72);
  padding: 2rem;
}

.relationship-node {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  margin-block: 1rem;
  border: 1px solid var(--line);
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.72);
  padding: 1rem 1.2rem;
  font-family: var(--font-sans);
  font-size: 0.95rem;
  font-weight: 800;
  letter-spacing: 0.02em;
}

@media (max-width: 780px) {
  body { font-size: 17px; }
  .nav-title-link { width: 100%; text-align: center; }
}
''')

write('client/index.html', r'''
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="A bright, accessible literary reference atlas for Dostoevsky novels, with guides to characters, places, plot points, and relationships." />
    <title>Dostoevsky Literary Guide</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
''')

write('server/literaryData.test.ts', r'''
import { describe, expect, it } from "vitest";
import { getAllBooks, getBookBySlug, literaryLibrary, searchLibrary } from "../shared/literaryData";
import { appRouter } from "./routers";
import type { TrpcContext } from "./_core/context";

function createPublicContext(): TrpcContext {
  return {
    user: null,
    req: { protocol: "https", headers: {} } as TrpcContext["req"],
    res: { clearCookie: () => undefined } as unknown as TrpcContext["res"],
  };
}

describe("literary data", () => {
  it("keeps an author-scoped data model while exposing three launch books", () => {
    expect(literaryLibrary.authors).toHaveLength(1);
    expect(literaryLibrary.authors[0]?.books).toHaveLength(3);
    expect(getAllBooks().map((book) => book.slug)).toEqual([
      "crime-and-punishment",
      "the-brothers-karamazov",
      "demons",
    ]);
    expect(literaryLibrary.futureExpansionTargets).toContain("Cormac McCarthy");
    expect(literaryLibrary.futureExpansionTargets).toContain("Gene Wolfe");
  });

  it("populates every launch book with guides and relationship records", () => {
    for (const book of getAllBooks()) {
      expect(book.characters.length).toBeGreaterThanOrEqual(10);
      expect(book.places.length).toBeGreaterThanOrEqual(5);
      expect(book.plotPoints.length).toBeGreaterThanOrEqual(7);
      expect(book.relationships.length).toBeGreaterThanOrEqual(6);
    }
  });

  it("searches across characters, places, and plot points", () => {
    expect(searchLibrary("Sonya").some((result) => result.category === "characters")).toBe(true);
    expect(searchLibrary("monastery").some((result) => result.bookSlug === "the-brothers-karamazov")).toBe(true);
    expect(searchLibrary("nihilism").some((result) => result.bookSlug === "demons")).toBe(true);
  });
});

describe("literature router", () => {
  it("lists, retrieves, and searches literary content", async () => {
    const caller = appRouter.createCaller(createPublicContext());
    const books = await caller.literature.books();
    expect(books).toHaveLength(3);

    const book = await caller.literature.book({ slug: "crime-and-punishment" });
    expect(book.title).toBe("Crime and Punishment");

    const relationships = await caller.literature.relationships({ slug: "demons" });
    expect(relationships.length).toBeGreaterThanOrEqual(6);

    const results = await caller.literature.search({ query: "Raskolnikov" });
    expect(results[0]?.bookSlug).toBe("crime-and-punishment");
  });
});
''')

print('Literary app files generated.')
