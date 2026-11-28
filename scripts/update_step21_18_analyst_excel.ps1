# M02 Step 21.18 — update existing master Excel with analyst recall QA.
$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$file=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if(!(Test-Path $file)){throw 'Missing master workbook'}
Copy-Item $file (Join-Path $env:TEMP 'AD688_Evidence_Register_before_Step21.18.xlsx') -Force

function Add-RecordsTab {
 param($wb,[string]$name,[object[]]$headers,[object[]]$rows,[int[]]$widths)
 $old=$null
 try{$old=$wb.Worksheets.Item($name)}catch{}
 if($old){$old.Delete()}
 $ws=$wb.Worksheets.Add();$ws.Name=$name
 $nr=$rows.Count+1;$nc=$headers.Count
 $cells=[object[,]]::new($nr,$nc)
 for($c=0;$c -lt $nc;$c++){$cells[0,$c]=$headers[$c]}
 for($i=0;$i -lt $rows.Count;$i++){
    if($rows[$i].Count -ne $nc){throw "Invalid row width $name #$i"}
    for($j=0;$j -lt $nc;$j++){$cells[($i+1),$j]=$rows[$i][$j]}
 }
 $range=$ws.Range($ws.Cells(1,1),$ws.Cells($nr,$nc))
 $range.Value2=$cells;$range.WrapText=$true;$range.VerticalAlignment=-4160
 $head=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$nc))
 $head.Interior.Color=7031584;$head.Font.Bold=$true;$head.Font.Color=16777215;$head.RowHeight=30
 for($j=1;$j -le $nc;$j++){$ws.Columns.Item($j).ColumnWidth=$widths[$j-1]}
 if($nr -ge 2){$ws.Range($ws.Cells(2,1),$ws.Cells($nr,$nc)).RowHeight=45}
 $null=$range.AutoFilter()
 $ws.Activate();$null=$ws.Range('A2').Select();$wb.Application.ActiveWindow.FreezePanes=$true
 return $ws
}
$all=Import-Csv (Join-Path $repo 'outputs\step21_16_adjacent_analyst_coverage.csv')
$r1=Import-Csv (Join-Path $repo 'research\step21_17_r1_analyst_decisions.csv')
if($all.Count -ne 57 -or (($all|Measure-Object -Property posting_records -Sum).Sum) -ne 73){throw 'Coverage audit does not reconcile to 57/73'}
if($r1.Count -ne 5 -or (($r1|Measure-Object -Property posting_records -Sum).Sum) -ne 8){throw 'R1 decisions do not reconcile to 5/8'}

$allRows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $all){$allRows.Add(@($r.duty_review_priority,$r.title,[int]$r.posting_records,[int]$r.descriptions_available,[int]$r.description_missing,$r.source_soc_most_frequent,$r.status))}
$r1Rows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $r1){$r1Rows.Add(@($r.job_title,[int]$r.posting_records,[int]$r.descriptions_available,$r.provisional_disposition,$r.paraphrased_duties_evidence,$r.scope_note))}

$newCommits=@(
 @('21.15','Master Excel evidence register update','9acf3cc','Preserved original sheets, archived P1-P4 and false negatives'),
 @('21.16','Full coverage of 73 adjacent Analyst postings','0fae1e5','57 titles, 62 described and 11 missing'),
 @('21.17','Targeted R1 analyst duty review','9954ecc','8 postings, 7 described, no direct primary acceptance')
)

$xl=$null;$wb=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $wb=$xl.Workbooks.Open($file)
 $null=Add-RecordsTab $wb 'M02 Analyst Recall' @('Priority','Job title','Postings','Text checked','Missing text','Source SOC','Status') $allRows.ToArray() @(30,49,14,16,15,36,56)
 $null=Add-RecordsTab $wb 'M02 R1 Decisions' @('Job title','Postings','Text checked','Disposition (PROVISIONAL)','Paraphrased duty evidence','Reason not strict core') $r1Rows.ToArray() @(55,14,17,37,58,58)
 $commits=$wb.Worksheets.Item('M02 Git Commits')
 $tracker=$wb.Worksheets.Item('Step Tracker')
 foreach($entry in $newCommits){
   $id=[string]$entry[0]
   $found=$false
   for($i=2;$i -le $commits.UsedRange.Rows.Count;$i++){if([string]$commits.Cells.Item($i,1).Text -eq $id){$found=$true;break}}
   if(!$found){
      $r=$commits.UsedRange.Rows.Count+1
      $commits.Cells.Item($r,1).Value2=$id
      $commits.Cells.Item($r,2).Value2=[string]$entry[1]
      $commits.Cells.Item($r,3).Value2=[string]$entry[2]
      $commits.Cells.Item($r,4).Value2=('https://github.com/shoufengchen/AD688-G1-F26/commit/'+[string]$entry[2])
      $commits.Cells.Item($r,5).Value2=[string]$entry[3]
      $commits.Cells.Item($r,6).Value2='Pushed'
      $commits.Range($commits.Cells($r,1),$commits.Cells($r,6)).WrapText=$true
      $commits.Rows.Item($r).RowHeight=35
   }
   $existing=$false
   for($i=2;$i -le $tracker.UsedRange.Rows.Count;$i++){if([string]$tracker.Cells.Item($i,1).Text -eq $id){$existing=$true;break}}
   if(!$existing){
      $r=$tracker.UsedRange.Rows.Count+1
      $tracker.Cells.Item($r,1).Value2=$id
      $tracker.Cells.Item($r,2).Value2=[string]$entry[1]
      $tracker.Cells.Item($r,3).Value2='Completed and pushed'
      $tracker.Cells.Item($r,4).Value2=('Commit '+[string]$entry[2])
      $tracker.Cells.Item($r,5).Value2='Group 1'
      $tracker.Cells.Item($r,6).Value2=[string]$entry[3]
   }
 }
 $summary=$wb.Worksheets.Item('M02 Review Summary')
 $existingLabels=@{}
 for($i=2;$i -le $summary.UsedRange.Rows.Count;$i++){$existingLabels[[string]$summary.Cells.Item($i,1).Text]=$true}
 foreach($entry in @(
    @('Remaining Analyst false-negative posts',65,'R2=25 / R3=40 still awaiting detailed review','outputs/step21_16_adjacent_analyst_metadata.json'),
    @('R1 high-priority Analyst review',8,'7 described / 1 missing; zero strict core accepted','outputs/step21_17_r1_analyst_review_summary.json')
  )){
   if(!$existingLabels.ContainsKey($entry[0])){
     $r=$summary.UsedRange.Rows.Count+1
     for($j=0;$j -lt 4;$j++){$summary.Cells.Item($r,$j+1).Value2=[string]$entry[$j]}
     $summary.Rows.Item($r).RowHeight=42
   }
 }
 $issues=$wb.Worksheets.Item('M02 Open Issues')
 for($i=2;$i -le $issues.UsedRange.Rows.Count;$i++){
     if([string]$issues.Cells.Item($i,1).Text -eq 'O1'){
       $issues.Cells.Item($i,3).Value2='Review R2=25 and R3=40 remaining analyst-boundary records'
       $issues.Cells.Item($i,4).Value2='R1=8 verified; R2/R3 still title-level screening, not final cohort'
       $issues.Cells.Item($i,5).Value2='outputs/step21_16_adjacent_analyst_coverage.csv'
     }
 }
 $wb.Save()
 foreach($s in $wb.Worksheets){Write-Output ('SHEET '+$s.Name+' rows='+$s.UsedRange.Rows.Count)}
 if($wb.Worksheets.Item('M02 Analyst Recall').UsedRange.Rows.Count -ne 58){throw 'Analyst recall sheet missing rows'}
 if($wb.Worksheets.Item('M02 R1 Decisions').UsedRange.Rows.Count -ne 6){throw 'R1 decision sheet missing rows'}
 if($wb.Worksheets.Item('M02 Git Commits').UsedRange.Rows.Count -lt 12){throw 'Commit list incomplete'}
 Write-Output ('MASTER_XLSX_VERIFIED=True SIZE='+((Get-Item $file).Length))
}finally{
 if($wb){$wb.Close($false)}
 if($xl){$xl.Quit();[Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
