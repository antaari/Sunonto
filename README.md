# Sunonto: an Ontology of *If on a winter's night a traveler*

## Italiano

Sunonto è un’ontologia OWL progettata per rappresentare *Se una notte d’inverno un viaggiatore* di Italo Calvino. Il modello descrive la stratificazione narrativa, i livelli di realtà e finzione, la produzione delle opere e le relazioni tra personaggi, incipit e cornice.

## Modello

L’ontologia riusa e amplia vocabolari del patrimonio culturale e bibliografico: CIDOC CRM, LRMoo, FaBiO e Dublin Core. La gerarchia include, tra le altre, classi per espressioni reali e fittizie, personaggi, generi, attività testuali e livelli narrativi.

Le relazioni rappresentano autori e creazioni, somiglianze tra personaggi, apparizioni nei capitoli e legami tra i desideri di lettura della Lettrice e il genere degli incipit. Assiomi OWL e regole SWRL consentono di inferire ruoli e livelli narrativi, distinguere autori reali e fittizi e propagare le apparizioni. Statement reificati registrano dichiarazioni interpretative e processi di creazione, insieme all’attore che formula ciascuna affermazione.

## Tecnologie

Python, RDFlib, Protegé 5.6.7

## File

- `progetto_v20c.ttl`: ontologia di base, senza statement.
- `progetto_AnnotationProperty.ttl`: versione con le annotation properties usate per rappresentare gli statement.
- `sunonto.ttl`: ontologia finale con gli statement.
- `sunonto_inferred.ttl`: ontologia con le inferenze esportate.
- `statement.py`: script per aggiungere gli statement.

## Collaborazione

Il progetto è stato svolto da Chiara Falcone e Arianna Antonilli. Chiara ha curato le classi Actor, Expression, Work e Manifestation e le relative proprietà e regole SWRL. Arianna ha curato Activity, Conceptual Object, Statement e Place, con le relative proprietà e regole SWRL.

## English

Sunonto is an OWL ontology designed to represent Italo Calvino’s *If on a winter’s night a traveler*. It models narrative layers, levels of reality and fiction, the creation of works, and relationships among characters, incipits, and the frame narrative.

## Model

The ontology reuses and extends vocabularies for cultural heritage and bibliographic description: CIDOC CRM, LRMoo, FaBiO, and Dublin Core. Its class hierarchy includes real and fictional expressions, characters, genres, textual activities, and narrative levels.

Relations represent authorship and creation, similarities between characters, appearances in chapters, and connections between the Reader’s reading wishes and the genre of each incipit. OWL axioms and SWRL rules support inferences about narrative roles and levels, distinguish real from fictional authors, and propagate character appearances. Reified statements record interpretive claims and creative processes, as well as the actor making each claim.

## Technologies

Python, RDFlib, Protegé 5.6.7

## Files

- `progetto_v20c.ttl`: base ontology without statements.
- `progetto_AnnotationProperty.ttl`: ontology with the annotation properties used to represent statements.
- `sunonto.ttl`: final ontology with statements.
- `sunonto_inferred.ttl`: ontology with exported inferences.
- `statement.py`: script for adding statements.

## Collaboration

The project was developed by Chiara Falcone and Arianna Antonilli. Chiara worked on the Actor, Expression, Work, and Manifestation classes and their related properties and SWRL rules. Arianna worked on Activity, Conceptual Object, Statement, and Place, with their related properties and SWRL rules.
