import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib
import warnings
warnings.filterwarnings('ignore')

def build_model():
    print("Loading dataset 'Dataset for Data Analytics.xlsx'...")
    try:
        df = pd.read_excel("Dataset for Data Analytics.xlsx")
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return
    
    print("\nDataset Shape:", df.shape)
    
    # Target Variable: OrderStatus
    # Let's predict the order status based on features
    features = ['Product', 'Quantity', 'UnitPrice', 'PaymentMethod', 'ItemsInCart', 'ReferralSource']
    X = df[features].copy()
    y = df['OrderStatus'].copy()
    
    print("\nFeatures used:", features)
    print("Target:", 'OrderStatus')
    
    # 1. Encode categorical features
    categorical_cols = ['Product', 'PaymentMethod', 'ReferralSource']
    label_encoders = {}
    
    for col in categorical_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col])
        label_encoders[col] = le
        
    # 2. Split dataset
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Scale numerical features
    scaler = StandardScaler()
    numerical_cols = ['Quantity', 'UnitPrice', 'ItemsInCart']
    X_train[numerical_cols] = scaler.fit_transform(X_train[numerical_cols])
    X_test[numerical_cols] = scaler.transform(X_test[numerical_cols])
    
    # 4. Train model (Random Forest is robust and handles classification well)
    print("\nTraining Random Forest Classifier model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 5. Evaluate the model
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # 6. Save model and preprocessing tools for deployment
    print("Saving model, encoders, and scaler to disk...")
    joblib.dump(model, 'order_status_model.pkl')
    joblib.dump(label_encoders, 'label_encoders.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    print("Files saved successfully! (order_status_model.pkl, label_encoders.pkl, scaler.pkl)")

if __name__ == "__main__":
    build_model()
