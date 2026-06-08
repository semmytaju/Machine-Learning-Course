<?php
// Google API Key
$apiKey = "AIzaSyDAISodU6kzRRThPsBMKaG1X7DP-KJSD_4"; // Google API Key
$response = "";

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (isset($_FILES['image']) && $_FILES['image']['error'] === UPLOAD_ERR_OK) {
        // Path sementara untuk file yang di-upload
        $imagePath = $_FILES['image']['tmp_name'];

        // Encode gambar ke base64
        $imageData = base64_encode(file_get_contents($imagePath));

        // URL endpoint API
        $url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={$apiKey}";

        // Prompt Engineering berupa Data JSON
        $data = [
            "contents" => [
                [
                    "parts" => [
                        ["text" => "jenis_bencana, klasifikasi_bencana (alam, non-alam, sosial), level_kerusakan (ringan, sedang, berat, total), 
									jumlah_orang_terpantau, deskripsi_singkat_ai (max 2 kalimat 50 kata), kondisi_cuaca dan hubungi_instansi_terkait. 
									Output dalam format json saja."],
                        ["inline_data" => [
                            "mime_type" => "image/png",
                            "data" => $imageData
                        ]]
                    ]
                ]
            ]
        ];

        // Konversi data ke JSON
        $jsonData = json_encode($data);

        // Inisialisasi dan setup opsi cURL
        $ch = curl_init($url);
        curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json', ]);
        curl_setopt($ch, CURLOPT_POST, true);
        curl_setopt($ch, CURLOPT_POSTFIELDS, $jsonData);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);

        // Eksekusi permintaan cURL
        $response = curl_exec($ch);

        // Tutup cURL
        curl_close($ch);
    } else {
        $response = json_encode(["error" => "Gagal mengupload gambar."]);
    }
}

?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LLM Image Analysis</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <div class="container mt-5">
        <h1 class="text-center">Identifikasi Bencana Alam</h1>
        <form method="post" enctype="multipart/form-data" class="mt-4">
            <div class="input-group mb-3">
                <input type="file" name="image" id="image" class="form-control" accept="image/*" required>
                <button type="submit" class="btn btn-primary">Analyze</button>
            </div>
        </form>

        <?php if (!empty($response)) : ?>
            <div class="mt-5">
                <h2>LLM Gemini API 1.5 Flash Output:</h2>
                <?php
					$responseData = json_decode($response, true);
					if (isset($responseData['candidates'][0]['content']['parts'][0]['text'])) {
						$rawJsonText = $responseData['candidates'][0]['content']['parts'][0]['text']; // get responds
						$cleanJsonText = trim(str_replace(["```json", "```"], "", $rawJsonText)); // Hapus tanda ```json dan ```
						$jsonOutput = json_decode($cleanJsonText, true); // Decode JSON 

						if (json_last_error() === JSON_ERROR_NONE && is_array($jsonOutput)) {
							echo '<table class="table table-striped table-bordered mt-3">';
							echo '<thead><tr><th>Key</th><th>Value</th></tr></thead><tbody>';
							foreach ($jsonOutput as $key => $value) {
								echo '<tr><td>' . htmlspecialchars($key) . '</td><td>' . htmlspecialchars($value) . '</td></tr>';
							}
							echo '</tbody></table>';
						} else {
							echo '<p>Invalid JSON format after cleaning.</p>';
						}
					} else {
						echo '<p>No valid response from API.</p>';
					}
                ?>
            </div>
        <?php endif; ?>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
