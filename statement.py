from rdflib import Graph, Namespace, RDF, OWL, URIRef

g = Graph()
g.parse("progetto_v20c.ttl", format = 'ttl')
sunonto = Namespace("http://www.semanticweb.org/chiarafalcone/ontologies/2026/5/untitled-ontology-8/")
crm = Namespace("http://www.cidoc-crm.org/cidoc-crm/")
lrmoo = Namespace("http://iflastandards.info/ns/lrm/lrmoo/")


add_list = [(sunonto.hasSubject, RDF.type, OWL.AnnotationProperty),
(sunonto.hasPredicate, RDF.type, OWL.AnnotationProperty),
(sunonto.hasObject, RDF.type, OWL.AnnotationProperty),
(sunonto.assertedBy, RDF.type, OWL.AnnotationProperty)]

for triple in add_list:
    g.add(triple)
    g.serialize("progetto_AnnotationProperty.ttl", format='ttl')

#definiamo la funzione per aggiungere rapidamente le triple degli statement

def add_statement(graph: Graph,
                   stat: URIRef,
                   subj: URIRef,
                   pred: URIRef,
                   obj:URIRef,
                   asserted:URIRef,
                   apparition:URIRef) -> Graph:
    statement = [(stat, RDF.type, RDF.Statement),
               (stat, sunonto.hasSubject, subj),
               (stat, sunonto.hasPredicate, pred),
               (stat, sunonto.hasObject, obj),
               (stat, sunonto.assertedBy, asserted),
               (stat, sunonto.appearsIn, apparition)]
    for triple in statement:
        graph.add(triple)
    return graph

#InterpretationStatement

add_statement(g, sunonto.Incipit01GenreStatement,
               sunonto.Incipit01,
               sunonto.hasGenre,
               sunonto.RomanzoNebbia,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit02GenreStatement,
               sunonto.Incipit02,
               sunonto.hasGenre,
               sunonto.RomanzoCorposo,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit03GenreStatement,
               sunonto.Incipit03,
               sunonto.hasGenre,
               sunonto.RomanzoSimbolico,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit04GenreStatement,
               sunonto.Incipit04,
               sunonto.hasGenre,
               sunonto.RomanzoPolitico,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit05GenreStatement,
               sunonto.Incipit05,
               sunonto.hasGenre,
               sunonto.RomanzoCritico,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit06GenreStatement,
               sunonto.Incipit06,
               sunonto.hasGenre,
               sunonto.RomanzoAngoscia,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit07GenreStatement,
               sunonto.Incipit07,
               sunonto.hasGenre,
               sunonto.RomanzoLogico,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit08GenreStatement,
               sunonto.Incipit08,
               sunonto.hasGenre,
               sunonto.RomanzoPerversione,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit09GenreStatement,
               sunonto.Incipit09,
               sunonto.hasGenre,
               sunonto.RomanzoTellurico,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

add_statement(g, sunonto.Incipit10GenreStatement,
               sunonto.Incipit10,
               sunonto.hasGenre,
               sunonto.RomanzoApocalittico,
               sunonto.ItaloCalvinoExtradiegetic,
               sunonto.Preface)

#CreationStatement

add_statement(g, sunonto.Incipit01CreationStatement,
              sunonto.Incipit01,
              lrmoo.R4_embodies,
              sunonto.Incipit02,
              sunonto.Librarian,
              sunonto.FrameChapter02
)

add_statement(g, sunonto.Incipit03CreationStatement,
              sunonto.Incipit03Creation,
              crm.P14_carried_out_by,
              sunonto.UkkoAhti,
              sunonto.UzziTuzii,
              sunonto.FrameChapter03
              )

add_statement(g, sunonto.Incipit04CreationStatement01,
               sunonto.Incipit04,
               lrmoo.R76_is_derivative_of,
               sunonto.Incipit03,
               sunonto.Lotaria,
               sunonto.FrameChapter04)

add_statement(g, sunonto.Incipit04AuthorStatement,
               sunonto.UkkoAhti,
               sunonto.hasAlternate,
               sunonto.VortsViljandi,
               sunonto.Lotaria,
               sunonto.FrameChapter04)

add_statement(g, sunonto.Incipit04CreationStatement02,
              sunonto.Incipit04Creation,
              crm.P32_used_general_technique,
              sunonto.Translation,
              sunonto.ErmesMarana,
              sunonto.FrameChapter05
              )

add_statement(g, sunonto.Incipit04DerivationtionStatement01,
              sunonto.Incipit04,
              lrmoo.R76_is_derivative_of,
              sunonto.Incipit02,
              sunonto.ErmesMarana,
              sunonto.FrameChapter05
              )

add_statement(g, sunonto.Incipit04DerivationStatement02,
              sunonto.Incipit04,
              lrmoo.R76_is_derivative_of,
              sunonto.Incipit05,
              sunonto.DottorCavedagna,
              sunonto.FrameChapter05
              )

add_statement(g, sunonto.Incipit06CreationStatement01,
              sunonto.Incipit06Creation,
              crm.P14_carried_out_by,
              sunonto.SilasFlannery,
              sunonto.ErmesMarana,
              sunonto.FrameChapter06)

add_statement(g, sunonto.Incipit06CreationStatement02,
              sunonto.Incipit06Creation,
              crm.P32_used_general_technique,
              sunonto.Imitation,
              sunonto.ErmesMarana,
              sunonto.FrameChapter06)

add_statement(g, sunonto.Incipit06CreationStatement03,
              sunonto.Incipit06,
              lrmoo.R76_is_derivative_of,
              sunonto.Incipit05,
              sunonto.ErmesMarana,
              sunonto.FrameChapter06)

add_statement(g, sunonto.Incipit07CreationStatement01,
              sunonto.Incipit07Creation,
              crm.P32_used_general_technique,
              sunonto.Forgery,
              sunonto.Lettore,
              sunonto.FrameChapter07)

add_statement(g, sunonto.Incipit07CreationStatement02,
              sunonto.Incipit07Creation,
              crm.P32_used_general_technique,
              sunonto.Translation,
              sunonto.SilasFlannery,
              sunonto.FrameChapter08
              )

add_statement(g, sunonto.Incipit07CreationStatement03,
              sunonto.Incipit07,
              lrmoo.R76_is_derivative_of,
              sunonto.Incipit08,
              sunonto.SilasFlannery,
              sunonto.FrameChapter08
              )

add_statement(g, sunonto.Incipit09CreationStatement01,
              sunonto.Incipit09Creation,
              crm.P32_used_general_technique,
              sunonto.Forgery,
              sunonto.Corinna,
              sunonto.FrameChapter09
              )

add_statement(g, sunonto.Incipit09CreationStatement02,
              sunonto.Incipit09Creation,
              crm.P14_carried_out_by,
              sunonto.CalixtoBandera,
              sunonto.Corinna,
              sunonto.FrameChapter09
              )

add_statement(g, sunonto.Incipit09CreationStatement03,
              sunonto.Incipit09,
              lrmoo.R76_is_derivative_of,
              sunonto.Incipit08,
              sunonto.Corinna,
              sunonto.FrameChapter09
              )

add_statement(g, sunonto.Incipit10CreationStatement01,
              sunonto.Incipit10Creation,
              crm.P32_used_general_technique,
              sunonto.Modification,
              sunonto.ArkadianPorphyritch,
              sunonto.FrameChapter10
              )

add_statement(g, sunonto.Incipit10CreationStatement03,
              sunonto.Incipit10Creation,
              crm.P14_carried_out_by,
              sunonto.AnatolyAnatolin,
              sunonto.ArkadianPorphyritch,
              sunonto.FrameChapter10
              )

add_statement(g, sunonto.Incipit10CreationStatement02,
              sunonto.Incipit10,
              lrmoo.R76_is_derivative_of,
              sunonto.Incipit09,
              sunonto.ArkadianPorphyritch,
              sunonto.FrameChapter10
              )

g.serialize("sunonto.ttl",format="ttl")