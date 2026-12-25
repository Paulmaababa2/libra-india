"""Insert section 13 on the optional user survey into the method md. Run after descriptor.py."""
p='/srv/libra/india/LIBRA_India_method_and_coverage.md'
t=open(p,encoding='utf-8').read()
sec='''## 13. Optional user survey of service quality

The portal offers an optional survey that a library can run among its own users. It follows the gap model of service quality (Parasuraman et al., 1988), which also underlies LibQUAL+ (Association of Research Libraries, n.d.): each respondent rates the minimum acceptable, the desired and the perceived level of a service on a scale of 1 to 9. The adequacy gap is the perceived minus the minimum mean, and the superiority gap is the perceived minus the desired mean (Shoeb & Ahmed, 2020). The full form has 36 original statements, three for each of the eleven LIBRA dimensions and three for the library as place; the short form uses the first statement of each section (12 statements). Three overall questions are rated on a single scale of 1 to 9.

Responses can be entered on screen, collected on the printable paper form, or gathered in any spreadsheet or online form and imported through the blank CSV template. The portal reports, for each section and statement, the number of respondents, the three means, both gaps and, when at least ten respondents have rated all three statements of a section, Cronbach's alpha. Ratings in which the minimum exceeds the desired level are excluded and counted. Libraries that have taken part in LibQUAL+ can enter their official dimension means (affect of service, information control, library as place and overall) on a separate tab to obtain the same gap chart; the LibQUAL+ statements themselves are licensed by the Association of Research Libraries and are not reproduced.

The survey is a pilot instrument. Its statements have not yet been validated, and the factor structure of comparable instruments has not always held in South Asian settings (Ahmed & Shoeb, 2022; Rehman et al., 2014). All responses are stored only in the browser of the person entering them. Survey results are reported beside the LIBRA score and do not change any score, weight or rank.

'''
if '## 13. Optional user survey' not in t:
    t=t.replace('## References',sec+'## References',1)
refs={'Ahmed, S. M. Z., & Shoeb':'Ahmed, S. M. Z., & Shoeb, M. Z. H. (2022). A psychometric evaluation of the applicability of LibQUAL+® in a developing country perspective in Bangladesh. *Performance Measurement and Metrics, 23*(3/4), 53–66. https://doi.org/10.1108/PMM-06-2021-0034',
 'Association of Research Libraries. (n.d.)':'Association of Research Libraries. (n.d.). *LibQUAL+®*. Retrieved December 24, 2026, from https://www.arl.org/libqual/',
 'Parasuraman, A.':'Parasuraman, A., Zeithaml, V. A., & Berry, L. L. (1988). SERVQUAL: A multiple-item scale for measuring consumer perceptions of service quality. *Journal of Retailing, 64*(1), 12–40.',
 'Rehman, S. U.':'Rehman, S. U., Kyrillidou, M., & Hameed, I. (2014). Reliability and validity of a modified LibQUAL+® survey in Pakistan: An Urdu language experience. *Malaysian Journal of Library & Information Science, 19*(2), 83–102.',
 'Shoeb, M. Z. H., & Ahmed':'Shoeb, M. Z. H., & Ahmed, S. M. Z. (2020). How far are the public university libraries in Bangladesh meeting students\' expectations? An analysis of service quality through LibQUAL+ core items. *Performance Measurement and Metrics, 22*(1), 49–69. https://doi.org/10.1108/PMM-05-2020-0028'}
head,refsec=t.split('## References',1)
lines=[l for l in refsec.strip('\n').split('\n')]
for k,v in refs.items():
    if k not in refsec: lines.append(v)
body=[l for l in lines if l.strip()]
body.sort(key=lambda s:s.lower())
t=head+'## References\n\n'+'\n\n'.join(body)+'\n'
open(p,'w',encoding='utf-8').write(t); print('ok')
