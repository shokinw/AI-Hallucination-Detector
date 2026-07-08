


                    User
                     |
                     ↓
              Streamlit App
                  app.py
                     |
                     ↓

              Pipeline Engine
              pipeline.py

                     |
       --------------------------------
       |              |               |
       ↓              ↓               ↓

   NLI Model     Sentence-BERT     Bias Detector

       |              |               |
       ↓              ↓               ↓

 Contradiction   Similarity       Bias Score

       --------------------------------
                     |
                     ↓

             Report Generator

                     |
                     ↓

          Final Hallucination Report