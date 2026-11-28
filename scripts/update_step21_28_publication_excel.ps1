# M02 Step21.28 — record successful Quarto & Pages deployment in Excel.
$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if(!(Test-Path $path)){throw 'Missing master workbook'}
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step21_28.xlsx') -Force

$record=@(
  @('GitHub Quarto source commit','9401a88','https://github.com/shoufengchen/AD688-G1-F26/commit/9401a88','Pushed new Section 7'),
  @('Quarto Actions deployment','SUCCESS','https://github.com/shoufengchen/AD688-G1-F26/actions/runs/46168053316','Build completed'),
  @('GitHub Pages release','SUCCESS','https://github.com/shoufengchen/AD688-G1-F26/actions/runs/46168097802','Publication completed'),
  @('Live data_preparation.html','HTTP 200','https://shoufengchen.github.io/AD688-G1-F26/data_preparation.html','New provisional 36/95 table visible'),
  @('Primary career cohort','PROVISIONAL 36','outputs/step21_23_record_level_cohort_metadata.json','Not 36 confirmed vacancies'),
  @('Exact repeated job-ad text','10 records in 5 groups','outputs/step21_25_primary_candidate_data_qa_metadata.json','Not verified unique vacancies'),
  @('USD salary normalization','16 annual-unchanged numeric USD','outputs/step21_25_primary_candidate_data_qa_metadata.json','Original pay evidence not validated'),
  @('Master evidence register','UPDATED','docs/AD688_5132_Research_Evidence_Register.xlsx','All prior six original sheets preserved')
)
$logadd=@(
  @('21.26','Update master Excel with source QA','e3cd0ad','Excel contains dedup, salary and experience sheets'),
  @('21.27','Publish provisional data-preparation site section','9401a88','Quarto + Pages both Success; public page verified')
)
$xl=$null;$wb=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $wb=$xl.Workbooks.Open($path)
 $old=$null;try{$old=$wb.Worksheets.Item('M02 Publication QA')}catch{}
 if($old){$old.Delete()}
 $ws=$wb.Worksheets.Add();$ws.Name='M02 Publication QA'
 $n=$record.Count+1;$m=4
 $matrix=[object[,]]::new($n,$m)
 @('Verification','Observed result','Source or evidence URL','Limitations and notes')|ForEach-Object -Begin {$j=0} -Process {$matrix[0,$j]=$_;$j++}
 for($i=0;$i -lt $record.Count;$i++){for($j=0;$j -lt $m;$j++){$matrix[($i+1),$j]=$record[$i][$j]}}
 $rect=$ws.Range($ws.Cells(1,1),$ws.Cells($n,$m))
 # Excel COM occasionally fails to marshal small multidimensional PowerShell
 # arrays; write individual cells instead so error recovery is predictable.
 for($row=0;$row -lt $n;$row++){
   for($col=0;$col -lt $m;$col++){
     $ws.Cells.Item($row+1,$col+1).Value2=[string]$matrix[$row,$col]
   }
 }
 $rect.WrapText=$true;$rect.VerticalAlignment=-4160
 $h=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$m))
 $h.Interior.Color=7031584;$h.Font.Bold=$true;$h.Font.Color=16777215;$h.RowHeight=30
 $ws.Columns.Item(1).ColumnWidth=39;$ws.Columns.Item(2).ColumnWidth=30
 $ws.Columns.Item(3).ColumnWidth=80;$ws.Columns.Item(4).ColumnWidth=65
 $ws.Range($ws.Cells(2,1),$ws.Cells($n,$m)).RowHeight=47
 $null=$rect.AutoFilter()
 $ws.Activate();$null=$ws.Range('A2').Select();$xl.ActiveWindow.FreezePanes=$true
 $log=$wb.Worksheets.Item('M02 Git Commits')
 $track=$wb.Worksheets.Item('Step Tracker')
 foreach($e in $logadd){
  $step=[string]$e[0];$sha=[string]$e[2]
  $present=$false;for($i=2;$i -le $log.UsedRange.Rows.Count;$i++){if([string]$log.Cells.Item($i,1).Text -eq $step){$present=$true;break}}
  if(!$present){
   $i=$log.UsedRange.Rows.Count+1
   $log.Cells.Item($i,1).Value2=$step;$log.Cells.Item($i,2).Value2=[string]$e[1];$log.Cells.Item($i,3).Value2=$sha
   $log.Cells.Item($i,4).Value2=('https://github.com/shoufengchen/AD688-G1-F26/commit/'+$sha)
   $log.Cells.Item($i,5).Value2=[string]$e[3];$log.Cells.Item($i,6).Value2='Pushed';$log.Rows.Item($i).RowHeight=42
  }
  $present=$false;for($i=2;$i -le $track.UsedRange.Rows.Count;$i++){if([string]$track.Cells.Item($i,1).Text -eq $step){$present=$true;break}}
  if(!$present){
   $i=$track.UsedRange.Rows.Count+1
   $track.Cells.Item($i,1).Value2=$step;$track.Cells.Item($i,2).Value2=[string]$e[1]
   $track.Cells.Item($i,3).Value2='Completed and pushed';$track.Cells.Item($i,4).Value2=('Commit '+$sha)
   $track.Cells.Item($i,5).Value2='Group 1';$track.Cells.Item($i,6).Value2=[string]$e[3]
  }
 }
 $wb.Save()
 Write-Output ('PUBLICATION_QA_ROWS='+$wb.Worksheets.Item('M02 Publication QA').UsedRange.Rows.Count)
 Write-Output ('GIT_COMMITS_ROWS='+$wb.Worksheets.Item('M02 Git Commits').UsedRange.Rows.Count)
 Write-Output ('MASTER_XLSX_BYTES='+((Get-Item $path).Length))
 if($wb.Worksheets.Item('M02 Publication QA').UsedRange.Rows.Count -ne 9){throw 'Publication QA incomplete'}
 Write-Output 'PUBLICATION_EXCEL_VERIFIED=True'
}finally{
 if($wb){$wb.Close($false)}
 if($xl){$xl.Quit();[Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
