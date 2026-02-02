# French Train NLP System - T-AIA-901

## 📋 Project Overview

This project is a comprehensive Natural Language Processing (NLP) system designed to understand and process French language commands for train travel information and bookings. It combines multiple AI/ML techniques including Named Entity Recognition (NER), text classification, voice recognition, and pathfinding algorithms to create an intelligent train query system.

**Project Code:** T-AIA-901

## 🎯 Main Objectives

1. **Speech Recognition**: Process voice input in French
2. **Text Classification**: Determine if a user input is a valid train trip request
3. **Named Entity Recognition (NER)**: Extract departure cities, destination cities, and intermediate stops from user queries
4. **Route Optimization**: Find the shortest path between stations using Dijkstra's algorithm
5. **Data Integration**: Leverage SNCF (French National Railway) timetable data

## 📁 Project Structure

### Core Modules

#### **Voice Recognition** (`voice_recognition.py`)
- Speech-to-text conversion using Google Speech Recognition API
- Microphone selection and ambient noise adjustment
- French language support
- Audio input processing

#### **Dijkstra Algorithm** (`graphe/dijkstra.py`, `darius/code/dijkstra.py`)
- Graph-based shortest path finding between train stations
- Station data loading from timetables
- Visualization of train network graphs using NetworkX and Matplotlib
- Trip optimization

### NLP Components

#### **1. Classification Module** (`darius/code/classification/`, `dataset/classification/`)
**Purpose**: Distinguish valid train trip requests from non-trip sentences

**Techniques**:
- Dataset generation with data augmentation:
  - Synonym replacement (using WordNet)
  - Back-translation (using Google Translate)
  - Typo introduction
  - SMS language conversion
  - Random city insertion
- Supports multiple frameworks:
  - CamemBERT (French BERT variant)
  - Fine-tuning notebooks available

**Key Files**:
- `generate_dataset.py`: Automated dataset creation with augmentation
- Training datasets: `train_dataset.csv`, `val_dataset.csv`, `test_dataset.csv`
- Invalid sentences list for handling edge cases

#### **2. Extraction Module** (`darius/code/extraction/`, `dataset/extraction/`)
**Purpose**: Extract named entities (cities) from valid train queries

**Techniques**:
- NER tagging with BIO format (Begin-Inside-Outside):
  - B-DEP: Departure city
  - B-DEST: Destination city
  - B-INT: Intermediate stops
  - O: Other tokens
- Multiple approaches:
  - spaCy NER fine-tuning
  - BERT-based NER
  - KerasNLP models

**Key Files**:
- `generate_dataset.py`: Creates tagged datasets with entity annotations
- `train-trips-dataset-with-tags.csv`: Annotated training data
- Support for multi-word city names

### Machine Learning Models

#### **BERT-Based Models** (`bert_final/`)
Fine-tuned French BERT models for:
- Named Entity Recognition (NER) tasks
- Classification of train-related queries
- Demo notebooks with examples

**Files**:
- `demo_ner.ipynb`: Basic NER demonstration
- `demo_ner_final.ipynb`: Final optimized NER model
- `kera_nlp_v1.ipynb`: KerasNLP implementation
- `testNPl.ipynb`: Model testing suite

#### **spaCy Models** (`spacy/`)
Configuration and fine-tuning of spaCy pipelines:
- `config_ner.cfg`: NER pipeline configuration
- `config_textcat.cfg`: Text classification configuration
- `spacy_finetune_blank.ipynb`: Fine-tuning from scratch
- `spacy_finetune lg_model.ipynb`: Fine-tuning pre-trained models

#### **Training Modules** (`training/`)

**Classification Training** (`training/classification/`)
- CamemBERT fine-tuning
- Multi-epoch training scripts
- Validation and testing pipelines

**Extraction Training** (`training/extraction/`)
- NER model training
- Entity annotation handling
- Cross-validation support

### Datasets

#### **Dataset Organization** (`dataset/`)

- **`classification/`**: Classification task datasets
  - `train_dataset.csv`: 70% training split
  - `val_dataset.csv`: 15% validation split
  - `test_dataset.csv`: 15% test split
  - `phrases_dataset.csv`: Original phrase collection

- **`extraction/`**: NER task datasets
  - `extraction_dataset.txt`: Raw annotated text data
  - `train-trips-dataset-with-tags.csv`: BIO-tagged entities

- **`final_dataset/`**: Production-ready datasets
  - Pre-processed and validated data
  - `dataset.csv`: Final consolidated dataset

- **`dataset_simplifie/`**: Simplified versions for testing
  - Reduced dataset for quick iterations

- **`liste_gares/`**: French railway station data
  - Regional station information
  - Station list (`liste-des-gares.csv`)

### SNCF Data (`darius/data/data_sncf/`)
Real SNCF (Société Nationale des Chemins de fer Français) GTFS data:
- `agency.txt`: Transit agency information
- `stops.txt`: Station details and locations
- `routes.txt`: Train route information
- `stop_times.txt`: Timetable data
- `trips.txt`: Trip information
- `calendar.txt`: Service calendars
- `calendar_dates.txt`: Holiday and special dates
- `transfers.txt`: Connection information

## 🔧 Technology Stack

### Core Libraries
- **NLP & ML**:
  - spaCy: NER pipeline creation and fine-tuning
  - BERT/KerasNLP: Transformer-based models
  - CamemBERT: French-specific BERT model
  - NLTK: Natural Language Toolkit for linguistic features
  - Pandas: Data manipulation and analysis

- **Audio Processing**:
  - speech_recognition: Voice-to-text conversion
  - Google Speech Recognition API

- **Graph Processing**:
  - NetworkX: Graph creation and analysis
  - Matplotlib: Visualization

- **Translation & Augmentation**:
  - googletrans: Automatic translation for data augmentation
  - WordNet: Synonym replacement

### Development
- Jupyter Notebooks for experimentation and demonstration
- Python 3.x
- Virtual environment setup (`.venv`)

## 📊 Data Pipeline

```
User Voice Input
    ↓
[Voice Recognition] → French Text
    ↓
[Classification Model] → Is Valid Trip? 
    ↓
[NER Model] → Extract Entities (Departure, Destination, Stops)
    ↓
[Dijkstra Algorithm] → Find Shortest Route
    ↓
Trip Information & Recommendations
```

## 🚀 Getting Started

### Installation

1. **Clone the repository**
```bash
cd "T-AIA-901"
```

2. **Create and activate virtual environment**
```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows
# or
source .venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Core Dependencies
- networkx
- matplotlib
- Additional dependencies in various `requirements.txt` files across modules

### Quick Start Examples

#### 1. Voice Recognition
```bash
python voice_recognition.py
```
Allows real-time French speech input and transcription.

#### 2. Run NER Demo
Open and run one of the demo notebooks:
- `bert_final/demo_ner_final.ipynb`
- `spacy/spacy.ipynb`

#### 3. Find Route
```python
from graphe.dijkstra import *
stations = get_station()
G = create_graph(stations)
path = find_shortest_path(G, "Paris", "Lyon")
draw_graph(G)
```

#### 4. Generate Training Data
```bash
python darius/code/classification/generate_dataset.py
python darius/code/extraction/generate_dataset.py
```

## 📈 Sample Input/Output

### Input Example
```
"Je voudrais aller de Toulouse à Bordeaux"
"Comment me rendre à Port-Boulet depuis la gare de Tours ?"
"Il y a-t-il des trains de Nantes à Montaigu"
"Une phrase sans origine ni destination"  # Invalid
"is there any train from Paris to Marseille ?" # Not French
```

### Expected Output
```
Trip_ID | Departure | Destination | Type
1       | Toulouse  | Bordeaux    | VALID_TRIP
2       | Tours     | Port-Boulet | VALID_TRIP
3       | Nantes    | Montaigu    | VALID_TRIP
4       | -         | -           | NOT_TRIP
5       | -         | -           | NOT_FRENCH
```

## 🔍 Model Evaluation

### Classification Metrics
- Accuracy: Ability to distinguish valid from invalid trip requests
- Precision/Recall: False positive/negative rate on classification

### NER Metrics
- Named Entity Recognition accuracy
- Proper extraction of departure/destination cities
- Handling of multi-word city names

## 📝 Dataset Details

### Classification Dataset Stats
- **Source**: Generated with augmentation from base phrases
- **Size**: ~6000+ augmented samples
- **Features**:
  - Original phrases
  - Augmented variations (synonyms, typos, back-translation)
  - Binary labels (valid_trip / not_trip)

### Extraction Dataset Stats
- **Format**: BIO tagging scheme
- **Entity Types**: 
  - Departure cities (B-DEP, I-DEP)
  - Destination cities (B-DEST, I-DEST)
  - Intermediate stops (B-INT, I-INT)
- **City Coverage**: 200+ French cities

## 🎓 Project Context

This is part of an NLP and AI course (T-AIA-901) focusing on:
- Real-world NLP application development
- Data augmentation techniques
- Multi-stage NLP pipelines
- Integration of multiple ML models
- Handling multilingual and noisy input

## 🔗 Related Notebooks

- `pipeline/pipeline.ipynb`: End-to-end pipeline demonstration
- `training/classification/nlp_finetune.ipynb`: Classification model training
- `training/extraction/train-trips-ner.ipynb`: NER model training
- `training/extraction/extraction_finetune.ipynb`: Advanced extraction techniques

## 📚 Additional Resources

- **SNCF Data**: Real French railway data in GTFS format
- **Project PDF**: `T-AIA-901_project.pdf` - Detailed project specifications
- **Sample Data**: `darius/data/sample_nlp_input.txt` and `sample_nlp_output.txt`

## ⚙️ Advanced Configuration

### spaCy Configuration
- **NER Config**: `spacy/config_ner.cfg`
- **Classification Config**: `spacy/config_textcat.cfg`

### Model Training Parameters
- Fine-tuning epochs, learning rates, and batch sizes available in training notebooks
- Validation split: 15%
- Test split: 15%

## 🤝 Project Modules

| Module | Purpose | Key Files |
|--------|---------|-----------|
| Voice Recognition | Audio input processing | `voice_recognition.py` |
| Classification | Trip validity detection | `classification/generate_dataset.py` |
| Extraction | Entity extraction | `extraction/generate_dataset.py` |
| Graph/Routing | Path optimization | `graphe/dijkstra.py` |
| BERT Models | Transformer-based NLP | `bert_final/` |
| spaCy | Production NLP pipeline | `spacy/` |
| Training | Model fine-tuning | `training/` |
| Data | Datasets and augmentation | `dataset/` |

## 🐛 Known Limitations & Future Improvements

- Current system focuses on French language processing
- Requires valid SNCF data for optimal routing
- Could be extended with:
  - Real-time train information
  - User preferences and history
  - Fallback for out-of-vocabulary entities
  - Multi-modal input (text + voice combined)
  - Booking integration

## 📞 Support

For issues or questions regarding specific components:
- Check the demonstration notebooks in `bert_final/` and `spacy/`
- Review sample inputs in `darius/data/sample_nlp_*.txt`
- Refer to the project specification PDF

---

**Last Updated**: February 2026