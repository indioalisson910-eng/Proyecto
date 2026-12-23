$ErrorActionPreference = 'Stop'
$reportPath = 'C:\Dev\proyecto2doloressucre\documentacion\Informe_pruebas_y_anexos_Seguridad_Digital.docx'
$pdfPath = 'C:\Dev\proyecto2doloressucre\documentacion\revision\Informe_pruebas_y_anexos_Seguridad_Digital.pdf'
$wordApplication = $null
$reportDocument = $null
try {
  $wordApplication = New-Object -ComObject Word.Application
  $wordApplication.Visible = $false
  $wordApplication.DisplayAlerts = 0
  $wordApplication.AutomationSecurity = 3
  $reportDocument = $wordApplication.Documents.Open($reportPath, $false, $true)
  $reportDocument.Repaginate()
  $reportDocument.ExportAsFixedFormat($pdfPath, 17)
  Write-Output "Documento exportado a PDF para revisar su presentación."
} finally {
  if ($null -ne $reportDocument) { $reportDocument.Close(0) }
  if ($null -ne $wordApplication) { $wordApplication.Quit() }
}
