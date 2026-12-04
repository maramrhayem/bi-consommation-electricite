# \# Analyse de la consommation d'électricité domestique

# 

# Projet de Business Intelligence – ISG Bizerte

# 

# \*\*Auteures :\*\* Maram Rhayem et Zaineb Znaidi

# 

# \## Objectif

# 

# Analyser la consommation d'électricité de foyers selon la température extérieure, la saison, l'heure et le type d'appareil, à l'aide d'un pipeline de données moderne et d'un tableau de bord Power BI.

# 

# \## Données

# 

# \- Source : dataset Kaggle « Smart Home Energy Consumption » (`smart\_home\_energy\_consumption\_large.csv`)

# \- Lien : (ajouter le lien Kaggle ici)

# \- Volume : 100 000 mesures, 8 colonnes

# 

# | Colonne | Description |

# |---|---|

# | HOME\_ID | Identifiant du foyer |

# | APPLIANCE\_TYPE | Type d'appareil |

# | ENERGY\_KWH | Consommation (kWh) |

# | USAGE\_TIME | Heure de la mesure |

# | USAGE\_DATE | Date de la mesure |

# | OUTDOOR\_TEMP\_C | Température extérieure (°C) |

# | SEASON | Saison |

# | HOUSEHOLD\_SIZE | Nombre de personnes du foyer |

# 

# \## Architecture

# 

# ```

# PostgreSQL (Docker) → Debezium → Kafka → MinIO (S3)

# &#x20;       → Snowflake RAW → dbt (CLEANED → BUSINESS\_READY) → Power BI

# ```

# 

# | Étape | Outil | Rôle |

# |---|---|---|

# | Source | PostgreSQL (Docker) | Base de données d'origine |

# | Capture des changements (CDC) | Debezium + Kafka | Transmission des données en continu |

# | Stockage | MinIO (compatible S3) | Stockage des fichiers |

# | Entrepôt | Snowflake | Couches RAW, CLEANED, BUSINESS\_READY |

# | Traitement | dbt Cloud | Nettoyage et modélisation |

# | Visualisation | Power BI Desktop | Tableau de bord |

# | Collaboration | Git + GitHub | Branches et Pull Requests |

# 

# \## Couches de l'entrepôt (Snowflake)

# 

# | Couche | Contenu |

# |---|---|

# | RAW | Données brutes : table `ENERGY\_CONSUMPTION` |

# | CLEANED | `stg\_energy` : doublons supprimés, textes nettoyés, colonnes heure, mois et année ajoutées |

# | BUSINESS\_READY | Schéma en étoile prêt pour Power BI |

# 

# \## Modèle de données (schéma en étoile)

# 

# ```

# &#x20;             dim\_date

# &#x20;                │

# dim\_appareil ── fait\_consommation ── dim\_foyer

# ```

# 

# \- \*\*fait\_consommation\*\* : consommation (kWh), température, heure, tranche de température (Froid, Doux, Chaud)

# \- \*\*dim\_date\*\* : date, année, mois, jour, saison

# \- \*\*dim\_appareil\*\* : type d'appareil

# \- \*\*dim\_foyer\*\* : foyer et taille du foyer

# 

# Des tests dbt vérifient l'unicité et l'absence de valeurs vides des clés.

# 

# \## Tableau de bord

# 

# \- 3 indicateurs : consommation totale, moyenne et pic (kWh)

# \- Consommation totale par mois

# \- Répartition par appareil

# \- Consommation moyenne selon la température

# \- Consommation totale par saison

# \- Filtre par type d'appareil

# 

# \## Principaux résultats

# 

# \- La consommation moyenne reste stable, autour de 1,5 kWh par mesure.

# \- La température et la saison ont un effet très faible sur la consommation dans ce dataset.

# \- Les quatre saisons ont une consommation totale proche.

# 

# \## Structure du dépôt

# 

# ```

# bi-consommation-electricite/

# ├── ingestion/     → PostgreSQL, Kafka, Debezium, MinIO (Zaineb)

# ├── dbt\_energy/    → modèles dbt et tests (Maram)

# ├── sql/           → scripts de création et de vérification Snowflake

# ├── powerbi/       → tableau de bord (dashboard\_energie.pbix)

# └── README.md

# ```

# 

# \## Répartition du travail

# 

# | Personne | Partie |

# |---|---|

# | Zaineb Znaidi | Ingestion : PostgreSQL, Debezium, Kafka, MinIO, chargement dans Snowflake |

# | Maram Rhayem | Analyse : Snowflake, dbt, Power BI |

# 

# \## Reproduire le projet

# 

# 1\. Exécuter `sql/01\_creation\_entrepot.sql` dans Snowflake.

# 2\. Charger les données dans `ENERGY\_DB.RAW.ENERGY\_CONSUMPTION` (pipeline d'ingestion ou import du CSV).

# 3\. Dans dbt : `dbt run` puis `dbt test`.

# 4\. Ouvrir `powerbi/dashboard\_energie.pbix` et cliquer sur \*\*Actualiser\*\*.

