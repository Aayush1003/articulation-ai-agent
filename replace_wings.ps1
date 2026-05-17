$pattern = '(?i)\btcs elevate wings 1\b|\btcs wings 1\b|\bwings 1\b|\bwings1\b'
$files = Get-ChildItem -Path 'c:\Users\Dell\Desktop\github-repo\Special\articulation-ai-agent' -Recurse -File -Include *.md,*.py
foreach ($file in $files) {
    $content = [System.IO.File]::ReadAllText($file.FullName)
    if ($content -match $pattern) {
        $newContent = [System.Text.RegularExpressions.Regex]::Replace($content, $pattern, 'Exams')
        [System.IO.File]::WriteAllText($file.FullName, $newContent)
    }
}
