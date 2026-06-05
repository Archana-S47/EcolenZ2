import numpy as np
from sklearn.linear_model import LinearRegression


# -------------------------------------------------
# DATASET GENERATOR
# -------------------------------------------------
def generate_dataset(n=400):
    np.random.seed(42)

    green = np.random.uniform(0, 100, n)
    rain = np.random.uniform(-20, 50, n)
    temp = np.random.uniform(0, 5, n)
    pop = np.random.uniform(1, 10, n)
    humidity = np.random.uniform(40, 90, n)

    # Synthetic relationships
    flood = 50 + rain*0.9 - green*0.3 + pop*2 + np.random.normal(0,5,n)
    heat = 40 + temp*14 - green*0.25 + pop*1.5 + np.random.normal(0,5,n)
    air = 60 + temp*2 + pop*3 - green*0.35 + np.random.normal(0,5,n)

    X = np.column_stack([green, rain, temp, pop, humidity])
    y = np.column_stack([flood, heat, air])

    return X, y


# -------------------------------------------------
# MODEL TRAIN
# -------------------------------------------------
def train_models():
    X, y = generate_dataset()

    models = []

    for i in range(3):
        m = LinearRegression()
        m.fit(X, y[:, i])
        models.append(m)

    return models


# -------------------------------------------------
# PREDICT
# -------------------------------------------------
def predict_risks(models, green, rain, temp, pop, humidity):
    x = np.array([[green, rain, temp, pop, humidity]])

    flood = models[0].predict(x)[0]
    heat = models[1].predict(x)[0]
    air = models[2].predict(x)[0]

    # clamp
    flood = float(np.clip(flood, 0, 100))
    heat = float(np.clip(heat, 0, 100))
    air = float(np.clip(air, 0, 100))

    resilience = 100 - (0.4*flood + 0.3*heat + 0.3*air)

    return flood, heat, air, resilience
# -------------------------------------------------
# SENSITIVITY ANALYSIS
# -------------------------------------------------
def sensitivity_analysis(models, baseline, green, rain, temp, pop):
    import numpy as np

    green_range = np.linspace(0, 100, 20)
    resilience_vals = []

    for g in green_range:
        flood, heat, air, resilience = predict_risks(
            models,
            g,
            rain,
            temp,
            pop,
            baseline["humidity"]
        )
        resilience_vals.append(resilience)

    return green_range, resilience_vals
# -------------------------------------------------
# OPTIMIZER
# -------------------------------------------------
def optimize_green(models, baseline, rain, temp, pop):
    import numpy as np

    best_g = 0
    best_res = -999

    for g in np.linspace(0, 100, 30):
        flood, heat, air, res = predict_risks(
            models,
            g,
            rain,
            temp,
            pop,
            baseline["humidity"]
        )

        if res > best_res:
            best_res = res
            best_g = g

    return best_g, best_res