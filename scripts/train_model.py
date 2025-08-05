import os
import tensorflow as tf

# --- Paths ---
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
data_dir = os.path.join(base_dir, "dataset", "RealWaste")

# --- Image preprocessing ---
image_size = (128, 128)
batch_size = 32

datagen = tf.keras.preprocessing.image.ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2
)

train_generator = datagen.flow_from_directory(
    data_dir,
    target_size=image_size,
    batch_size=batch_size,
    subset="training",
    class_mode="categorical"
)

val_generator = datagen.flow_from_directory(
    data_dir,
    target_size=image_size,
    batch_size=batch_size,
    subset="validation",
    class_mode="categorical"
)

# --- Model ---
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(128, 128, 3)),
    tf.keras.layers.Conv2D(32, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(train_generator.num_classes, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# --- Training ---
model.fit(train_generator, validation_data=val_generator, epochs=10)

# --- Save model ---
model_path = os.path.join(base_dir, "model", "trained_model.h5")
os.makedirs(os.path.dirname(model_path), exist_ok=True)
model.save(model_path)

# --- Print class map for inference.py ---
print("✅ Model trained and saved to:", model_path)
print("📂 Class Indices:", train_generator.class_indices)
