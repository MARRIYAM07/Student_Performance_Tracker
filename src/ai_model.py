import numpy as np
import os


def prepare_data(df):
    print("─" * 50)
    print("  DATA PREPARATION")
    print("─" * 50)
    X = df['Hours_Studied'].values.astype(float)
    y = df['Final_Score'].values.astype(float)
    print(f"  [✓] Feature (X) — Hours_Studied : {X}")
    print(f"  [✓] Target  (y) — Final_Score   : {y}")
    print(f"  [✓] Dataset size                : {len(X)} students")
    print("─" * 50 + "\n")
    return X, y


def normalize(X):
    x_min = X.min()
    x_max = X.max()
    X_norm = (X - x_min) / (x_max - x_min)
    return X_norm, x_min, x_max


def compute_loss(y_actual, y_predicted):
    N = len(y_actual)
    loss = (1 / N) * np.sum((y_predicted - y_actual) ** 2)
    return loss


def compute_gradients(X, y_actual, y_predicted):
    N = len(y_actual)
    error = y_predicted - y_actual
    dL_dm = (2 / N) * np.sum(error * X)
    dL_db = (2 / N) * np.sum(error)
    return dL_dm, dL_db


def train_model(X, y, learning_rate=0.01, epochs=500, print_every=100):
    m = 0.0
    b = 0.0
    loss_history = []

    print("─" * 50)
    print("  GRADIENT DESCENT TRAINING")
    print("─" * 50)
    print(f"  Learning Rate : {learning_rate}")
    print(f"  Epochs        : {epochs}")
    print("─" * 50)

    for epoch in range(epochs + 1):
        y_predicted = m * X + b
        loss = compute_loss(y, y_predicted)
        loss_history.append(loss)
        dL_dm, dL_db = compute_gradients(X, y, y_predicted)
        m = m - learning_rate * dL_dm
        b = b - learning_rate * dL_db
        if epoch % print_every == 0:
            print(f"  Epoch {epoch:>4}:  Loss = {loss:>10.4f} | m = {m:.4f} | b = {b:.4f}")

    print("─" * 50)
    print(f"  [✓] Training complete! Final Loss: {loss:.4f}")
    print(f"  [✓] Learned weights → m = {m:.4f} | b = {b:.4f}")
    print("─" * 50 + "\n")
    return m, b, loss_history


def save_weights(m, b, x_min, x_max, output_path="data/weights.npy"):
    try:
        weights = np.array([m, b, x_min, x_max])
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        np.save(output_path, weights)
        print(f"[✓] Model weights saved to '{output_path}'")
        print(f"    Saved → m={m:.4f}, b={b:.4f}, x_min={x_min}, x_max={x_max}\n")
    except Exception as e:
        print(f"[✗] Error saving weights: {e}")


def load_weights(weights_path="data/weights.npy"):
    try:
        weights = np.load(weights_path)
        m, b, x_min, x_max = weights
        print(f"[✓] Weights loaded from '{weights_path}'")
        return m, b, x_min, x_max
    except FileNotFoundError:
        print(f"[✗] Weights file not found: '{weights_path}'")
        return None


def predict_score(hours_studied, m, b, x_min, x_max):
    x_norm = (hours_studied - x_min) / (x_max - x_min)
    predicted_score = m * x_norm + b
    predicted_score = max(0.0, min(100.0, predicted_score))
    return round(predicted_score, 2)


def assign_grade(score):
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "F"


def predict_all_students(df, m, b, x_min, x_max):
    print("─" * 50)
    print("  STUDENT PREDICTIONS")
    print("─" * 50)
    print(f"  {'Name':<12} {'Actual':>7} {'Predicted':>10} {'Grade':>6} {'Status':<12}")
    print("  " + "-" * 48)

    predicted_scores = []
    predicted_grades = []
    actual_grades    = []
    statuses         = []

    for _, row in df.iterrows():
        pred         = predict_score(row['Hours_Studied'], m, b, x_min, x_max)
        pred_grade   = assign_grade(pred)
        actual_grade = assign_grade(row['Final_Score'])
        if row['At_Risk'] or pred < 40:
            status = "AT RISK"
        else:
            status = "On Track"
        predicted_scores.append(pred)
        predicted_grades.append(pred_grade)
        actual_grades.append(actual_grade)
        statuses.append(status)
        print(f"  {row['Name']:<12} {row['Final_Score']:>7.1f} {pred:>10.2f} {pred_grade:>6}   {status}")

    print("─" * 50 + "\n")
    df = df.copy()
    df['Predicted_Score'] = predicted_scores
    df['Predicted_Grade'] = predicted_grades
    df['Actual_Grade']    = actual_grades
    df['Status']          = statuses
    return df


def print_regression_summary(m, b, x_min, x_max):
    print("─" * 50)
    print("  REGRESSION MODEL SUMMARY")
    print("─" * 50)
    print(f"  Weights → m = {m:.4f}, b = {b:.4f}")
    print(f"  X range → {x_min:.0f} to {x_max:.0f} hours\n")
    print("  Example Predictions:")
    for hours in [5, 10, 15, 20, 25]:
        score = predict_score(hours, m, b, x_min, x_max)
        grade = assign_grade(score)
        print(f"    {hours:>2} hours studied  ->  Predicted Score: {score:>6.2f}  ({grade})")
    print("─" * 50 + "\n")


def run_ai_model(df, learning_rate=0.01, epochs=500, weights_path="data/weights.npy"):
    print("\n" + "=" * 50)
    print("   AI MODEL MODULE - Minhal Fatima")
    print("=" * 50 + "\n")

    X_raw, y = prepare_data(df)
    X_norm, x_min, x_max = normalize(X_raw)

    print("  Training model using gradient descent (Chain Rule)...\n")
    m, b, loss_history = train_model(X_norm, y,
                                     learning_rate=learning_rate,
                                     epochs=epochs,
                                     print_every=100)

    save_weights(m, b, x_min, x_max, output_path=weights_path)
    print_regression_summary(m, b, x_min, x_max)
    df_with_predictions = predict_all_students(df, m, b, x_min, x_max)

    print("=" * 50)
    print("   AI MODEL MODULE COMPLETE")
    print("=" * 50 + "\n")

    return df_with_predictions


if __name__ == "__main__":
    import sys
    sys.path.append(".")

    from data_wrangler import run_data_wrangler

    cleaned_df = run_data_wrangler(csv_path="../data/students.csv")

    if cleaned_df is not None:
        result_df = run_ai_model(
            cleaned_df,
            learning_rate=0.01,
            epochs=500,
            weights_path="../data/weights.npy"
        )

        print("\nFinal DataFrame Preview:")
        cols = ['Name', 'Hours_Studied', 'Final_Score',
                'Predicted_Score', 'Actual_Grade', 'Predicted_Grade', 'Status']
        print(result_df[cols].to_string(index=False))