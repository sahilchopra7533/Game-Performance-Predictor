# game_model_train.py
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
import joblib

def train_and_save_game_model():
    # Load data
    df = pd.read_csv('game_data.csv')
    print(f"Dataset shape: {df.shape}")
    print(f"Win rate: {df['win'].mean():.2%}\n")
    
    # Split features and target
    X = df.drop(columns=['win'])
    y = df['win']
    
    # Define feature types
    numeric_features = ['reaction_time', 'apm', 'hours_played', 'ping', 
                       'team_coordination', 'aim_accuracy', 'map_knowledge']
    categorical_features = ['equipment_quality']
    
    # Preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(drop='first', handle_unknown='ignore'), categorical_features)
        ])
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples\n")
    
    # Save test data for later evaluation
    X_test.to_csv("game_X_test.csv", index=False)
    y_test.to_csv("game_y_test.csv", index=False)
    
    # Models to try
    models = {
        'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),
        'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),
        'GradientBoosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
        'SVM': SVC(probability=True, kernel='rbf', random_state=42)
    }
    
    best_model = None
    best_score = 0
    best_name = ""
    results = {}
    
    print("===== Training models for Game Performance =====")
    for name, model in models.items():
        # Build pipeline
        pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('classifier', model)])
        pipeline.fit(X_train, y_train)
        
        # Predictions
        y_pred = pipeline.predict(X_test)
        y_pred_proba = pipeline.predict_proba(X_test)[:, 1]
        
        # Metrics
        acc = accuracy_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        results[name] = {'accuracy': acc, 'roc_auc': roc_auc}
        print(f"{name:20} | Accuracy: {acc:.4f} | ROC-AUC: {roc_auc:.4f}")
        
        if acc > best_score:
            best_score = acc
            best_model = pipeline
            best_name = name
    
    print(f"\n{'='*50}")
    print(f"🏆 Best model: {best_name} with accuracy {best_score:.4f}")
    
    # Detailed evaluation of best model
    print(f"\nDetailed evaluation for {best_name}:")
    y_pred_best = best_model.predict(X_test)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred_best, target_names=['Loss', 'Win']))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred_best))
    
    # Cross-validation on best model
    cv_scores = cross_val_score(best_model, X, y, cv=5, scoring='accuracy')
    print(f"\n5-fold Cross-validation accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
    
    # Save best model
    joblib.dump(best_model, "game_best_model.pkl")
    print(f"\n✅ Saved game_best_model.pkl")
    
    # Feature importance (for tree-based models)
    if best_name in ['RandomForest', 'GradientBoosting']:
        print("\n📊 Top 5 Most Important Features:")
        # Get feature names after preprocessing
        preprocessor.fit(X_train)
        feature_names = (numeric_features + 
                        [f"equipment_quality_{cat}" for cat in sorted(X['equipment_quality'].unique()[1:])])
        
        importances = best_model.named_steps['classifier'].feature_importances_
        importance_df = pd.DataFrame({'feature': feature_names[:len(importances)], 
                                     'importance': importances})
        importance_df = importance_df.sort_values('importance', ascending=False)
        for i, row in importance_df.head(5).iterrows():
            print(f"   {row['feature']}: {row['importance']:.4f}")
    
    return best_model

if __name__ == "__main__":
    train_and_save_game_model()