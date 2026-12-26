# Who saw the new departure time?

**27 December 2026** · [日本語](#日本語) · [Review worksheet][sheet] · [Enquiry results](#enquiry-results)

An AI summary says **“All passengers were informed by 08:30.”** A dispatcher approved
a timetable change at 08:05. What would you need to check before publishing that sentence?

## Read the records

This fictional bus service has two departure displays. All times are local on the same day.
The example uses no passenger data.

| Time | Record | What it establishes |
| --- | --- | --- |
| 08:05 | The dispatcher approved notice N7, changing departure from 09:00 to 09:20. | The approved text and its scope. |
| 08:08 | The publishing service sent N7 to displays A and B. The request timed out. | An attempt. The timeout leaves the result open. |
| 08:23 | An observer recorded 09:00 on A. | A still showed the old time at that observation. |
| 08:27 | The messaging service queued N7 for 40 subscriptions. | The queue accepted 40 entries. The passenger count is unknown. |
| 08:31 | An observer recorded N7 showing 09:20 on B. | B showed the change at 08:31. Its first display time is unknown. |

**A defensible summary**

The dispatcher approved the change at 08:05. Display A still showed 09:00 at 08:23.
Display B showed 09:20 at 08:31. The records do not establish how many passengers
received the change by 08:30.

**Try one more record.** Add a timestamped observation of N7 on B at 08:29. You can
now place the new notice on B before the deadline. You still cannot say whether anyone
read it. To make a claim about *every passenger*, define the relevant group and the
evidence of receipt for each member. If that evidence is unavailable, report what each
channel actually showed.

Use the [worksheet][sheet] to record the exact claim, the notice version, the decision,
the attempted publication, the observation and the remaining gap. A rail platform change
raises the same question. In vehicle inspection, ask which record ties the result to a
particular vehicle and test, even when the facility has authority to inspect that class.

## Enquiry results

On 27 December, VeritasChain Standards Organization (VSO) sought technical feedback
or pointers to public guidance from **74 offices across 45 countries and territories**.
The questions covered vehicle approval and inspection (38), road transport operations
and passenger information (22), and rail operations and passenger services (14).
The recipients included national and regional regulators, inspection bodies and
specialist desks. The unit is an office. Several offices may belong to one administration.

| Latest evidence per office at 02:34 JST | Offices |
| --- | ---: |
| Automated registration with a reference number | 4 |
| Other automatic acknowledgement or routing notice | 14 |
| Holiday closure notice | 3 |
| Sent with delivery still unconfirmed | 52 |
| Delivery failed with no replacement route confirmed | 1 |
| **Total** | **74** |

The first attempts used 73 emails and one official form. Four emails failed and one
inbox reported it had closed. VSO redirected two enquiries by email and two through
official forms. Both replacement emails remain in the unconfirmed row. Both forms
returned reference numbers. The 78 actions count as 74 enquiries. Repeated notices from
one desk count once. A separate follow-up on an earlier enquiry is outside this total.

No substantive reply, formal acceptance or endorsement was recorded for this group
at the cutoff. The example is VSO's own illustration of the
[Verifiable AI Provenance Framework (VAP) v1.2.0 Draft 3][draft].

## 日本語

### 新しい発車時刻を誰が確認できたか

AIが「8時30分までに乗客全員に変更を知らせた」と要約しました。
運行管理者が変更を承認したのは8時05分です。この一文を公表する前に、何を確かめますか。

架空のバス便で、発車案内の表示器が2台あります。時刻はすべて同じ日の現地時刻です。
乗客の個人情報は使っていません。

| 時刻 | 記録 | 確認できること |
| --- | --- | --- |
| 08:05 | 運行管理者が、発車を9時から9時20分に変更する案内N7を承認した。 | 承認した文面と対象。 |
| 08:08 | 配信システムが表示器AとBにN7を送ったが、応答待ちで時間切れになった。 | 配信を試みた。反映の成否は不明。 |
| 08:23 | 観測者が表示器Aに「9時」と出ているのを記録した。 | この時点のAには変更前の時刻が出ていた。 |
| 08:27 | 通知システムが登録先40件をN7の送信待ちに入れた。 | 送信待ちは40件。乗客数は不明。 |
| 08:31 | 観測者が表示器BでN7の「9時20分」を確認した。 | この時点のBには変更が反映されていた。初めて表示した時刻は不明。 |

**記録から書ける要約**

運行管理者は8時05分に変更を承認した。表示器Aは8時23分に「9時」を表示し、
表示器Bは8時31分に「9時20分」を表示していた。8時30分までに変更を知った乗客の数は分からない。

**記録を1件加えるとどうなるか。** 8時29分にBでN7を確認した記録が見つかれば、
期限前にBで新しい案内が表示されたと分かります。それを誰が読んだかは依然として不明です。
「乗客全員」と書くには、対象となる乗客の範囲と、一人ひとりの受領を裏付ける証拠が必要です。
確認できない場合は、各経路で何を観測できたかに絞って報告します。

[検証シート][sheet]には、検証する一文、案内の版、判断、配信の試行、観測結果、未確認点を記録します。
鉄道の発車番線変更にも同じ問いが使えます。車両検査では、施設がその区分の車を検査できる場合でも、
特定の車両と検査結果を結び付ける記録がどれかを確かめます。

### 照会結果

12月27日、VeritasChain Standards Organization（VSO）は、**45の国・地域の74窓口**に
技術的な意見や参考になる公開資料を求めました。車両の認可・検査などが38件、
道路運送・旅客案内などが22件、鉄道の運行・旅客サービスなどが14件です。
国や地方の規制当局、検査機関、専門部署を含みます。同じ行政機関に複数の担当窓口がある場合もあります。

| 2時34分（日本時間）時点の各窓口の状況 | 窓口数 |
| --- | ---: |
| 受付番号を自動発行 | 4 |
| その他の自動応答・転送案内 | 14 |
| 休業案内 | 3 |
| 送信済みで到達は未確認 | 52 |
| 不達で代替経路は未確認 | 1 |
| **合計** | **74** |

初回はメール73通と公式フォーム1件です。メール4通が不達となり、別の1件は旧窓口の受付終了が分かりました。
このうち2件を別の公式メールに再送し、2件を公式フォームで再提出しました。
再送メール2件は到達未確認に、再提出したフォーム2件は番号発行済みに含めました。
送信操作は計78回で、照会先は74窓口です。同じ窓口からの複数の通知は1件とし、過去の別件への再提出は集計から除きました。

集計時点で、このグループからの技術的な回答、正式受理、支持表明は確認していません。
上の例はVSOが[Verifiable AI Provenance Framework（VAP）v1.2.0 草案第3版][draft]の
検証方法を説明するために作成しました。

[sheet]: https://github.com/veritaschain/vap-spec/blob/0dd7d6ddce655a22f96e2ecd3ee465ae945faf6b/experiments/decision-and-outcome-worksheet.md
[draft]: https://github.com/veritaschain/vap-spec/blob/0dd7d6ddce655a22f96e2ecd3ee465ae945faf6b/spec/v1.2/VAP_Framework_Specification.md
