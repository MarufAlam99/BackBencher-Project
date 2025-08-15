import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

def load_models():
    models = {}
    
    models['cnn'] = load_model('cnn_model.h5')
    with open('cnn_tokenizer.pkl', 'rb') as f:
        models['cnn_tokenizer'] = pickle.load(f)

    with open('nb_pipeline.pkl', 'rb') as f:
        models['nb'] = pickle.load(f)
    
    with open('lr_pipeline.pkl', 'rb') as f:
        models['lr'] = pickle.load(f)
    
    return models

def preprocess_text(text, model_type, models):
    if model_type == 'cnn':
    
        sequence = models['cnn_tokenizer'].texts_to_sequences([text])
        return pad_sequences(sequence, maxlen=200, padding='post', truncating='post')
    else:
        return [text]

def predict_sentiment(text, model_type, models):
    processed = preprocess_text(text, model_type, models)
    
    if model_type == 'cnn':
        pred = models['cnn'].predict(processed, verbose=0)[0][0]
        return int(pred >= 0.5)
    elif model_type in ['nb', 'lr']:
        return models[model_type].predict(processed)[0]
    else:
        raise ValueError("Invalid model type. Choose 'cnn', 'nb', or 'lr'.")

def main():
    print("Loading models...")
    models = load_models()
    print("Models loaded successfully!\n")
    
    while True:
        text = input("\nEnter a movie review (or 'quit' to exit): ").strip()
        if text.lower() == 'quit':
            break
        if not text:
            print("Please enter some text!")
            continue
            
        print("\n=== Sentiment Analysis Results ===")
        for model in ['nb', 'lr', 'cnn']:
            try:
                pred = predict_sentiment(text, model, models)
                print(f"{model.upper():<4} → {'Positive (1)' if pred == 1 else 'Negative (0)'}")
            except Exception as e:
                print(f"{model.upper():<4} → Error: {str(e)}")
        print("-" * 40)

if __name__ == "__main__":
    main()
