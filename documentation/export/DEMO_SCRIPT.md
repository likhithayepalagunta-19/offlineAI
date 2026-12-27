# Three-minute demo and pitch

Recorded from the running local UI. The waiting period is shortened in the edit; pilot timings are narrated as pilot results.

## home — 34 seconds

Vice Chancellor, students should not have to search hundreds of pages to answer a routine academic question. This prototype gives them a single place to ask about a published regulation and see the evidence. Our demonstration uses the G R I E T academic regulations and syllabus for Computer Science, Artificial Intelligence and Machine Learning. The PDF has two hundred and sixty three pages. The assistant runs locally on this Windows laptop and uses the document as its source, not the public web.

## waiting — 25 seconds

Here I ask which institution confers the undergraduate degree. The app first retrieves passages from the local index. A small model running on the laptop then drafts an answer from those passages, and the app checks the quoted text against the source. I have shortened the wait in this recording. It is not an instant answer.

## cited — 43 seconds

The answer is Jawaharlal Nehru Technological University Hyderabad. Notice that it links directly to PDF page six and shows the supporting words, so a student or adviser can check it. Those excerpts are evidence, not a promise that every model decision is right. If the app cannot verify a supporting quote, it reports insufficient evidence rather than showing a citation it cannot substantiate. The four question pilot exposed missed answers, and the selected model averaged about sixty five seconds per question on this laptop. The official evaluation is separate; these are not official accuracy results.

## navigator — 33 seconds

The attendance navigator is different. It applies verified rules directly, without asking the language model to interpret an individual case. With sixty five percent aggregate attendance and no condonation decision entered, it does not tell the student they qualify. It says condonation may be granted by the committee and is not automatic, then links to the attendance rule on PDF page seven. An adviser can confirm the actual decision.

## home — 45 seconds

Why run on the device? A question typed into this application stays in the local application rather than being sent to a hosted model. Published regulations make a good starting point. Before opening the tool to private records, the university would still need access controls, retention rules and an approved deployment. I would start with one academic office, one approved document and a short set of adviser verified questions. During the first week I would measure wrong answers, missed answers, citation quality and response time, and agree when to direct a student to a person. The goal is not to replace academic judgement. It is to make regulations easier to find and easier to verify. Thank you.
