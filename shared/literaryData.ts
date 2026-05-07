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
