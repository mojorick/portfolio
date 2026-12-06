import { useState } from 'react';
import { Download, FileText } from 'lucide-react';
import { personalInfo } from '../data/content';
import markets from '../data/resume-markets.json';
import type { Language } from '../types';

const generalLabels = {
  fr: { fr: 'Français', en: 'French' },
  en: { fr: 'Anglais', en: 'English' },
};

const marketCodes = Object.keys(markets) as (keyof typeof markets)[];
type ResumeId = Language | keyof typeof markets;

function getRequestedResume(): ResumeId | null {
  const requested = new URLSearchParams(window.location.search).get('cv');
  if (requested === 'fr' || requested === 'en') return requested;
  return marketCodes.find(code => code === requested) ?? null;
}

export function Resume({ lang }: { lang: Language }) {
  const [choice, setChoice] = useState(getRequestedResume);
  const [showPreview, setShowPreview] = useState(() => getRequestedResume() !== null && window.location.hash === '#cv');
  const fr = lang === 'fr';
  const selected = choice ?? lang;
  const market = selected === 'en' || selected === 'fr' ? null : markets[selected];
  const filename = `/cv/hemerick-morie-${selected}`;
  const pdfUrl = `${filename}.pdf`;
  const label = selected === 'en' || selected === 'fr' ? generalLabels[selected][lang] : markets[selected].label[lang];
  const pdfTitle = `${fr ? 'CV' : 'Résumé'} · ${personalInfo.name} · ${label}`;

  function selectResume(id: ResumeId) {
    setChoice(id);
    const url = new URL(window.location.href);
    url.searchParams.set('cv', id);
    url.hash = 'cv';
    window.history.replaceState(window.history.state, '', url);
  }

  return (
    <section id="cv" className="section-band resume-band" aria-labelledby="resume-title">
      <div className="site-shell">
        <div className="resume-header">
          <div>
            <h2 id="resume-title">{fr ? 'Curriculum vitæ' : 'Résumé'}</h2>
            <p className="section-intro">
              {fr ? 'Les CV par pays sont en anglais et disponibles en PDF et Word.' : 'Country-specific résumés are in English and available as PDF and Word files.'}
            </p>
          </div>
          <div className="resume-selection">
            <label htmlFor="resume-version">{fr ? 'Choisir un CV' : 'Choose a résumé'}</label>
            <select id="resume-version" value={selected} onChange={event => selectResume(event.target.value as ResumeId)}>
              <optgroup label={fr ? 'CV général' : 'General résumé'}>
                {(['fr', 'en'] as const).map(language => (
                  <option key={language} value={language}>{generalLabels[language][lang]}</option>
                ))}
              </optgroup>
              <optgroup label={fr ? 'Candidature par pays' : 'Apply by country'}>
                {marketCodes.map(code => (
                  <option key={code} value={code}>{markets[code].label[lang]}</option>
                ))}
              </optgroup>
            </select>
          </div>
        </div>
        {market && <p className="resume-target" lang="en">{market.title}</p>}
        <div className="button-row">
          <a className="site-button primary" href={pdfUrl} download>
            <Download size={17} aria-hidden="true" /> {fr ? 'Télécharger le PDF' : 'Download PDF'}
          </a>
          {market && (
            <a className="site-button secondary" href={`${filename}.docx`} download>
              <Download size={17} aria-hidden="true" /> {fr ? 'Télécharger le Word' : 'Download Word'}
            </a>
          )}
          <button type="button" className="site-button secondary" aria-expanded={showPreview} aria-controls="resume-preview" onClick={() => setShowPreview(!showPreview)}>
            <FileText size={17} aria-hidden="true" />
            {showPreview ? (fr ? 'Masquer l’aperçu' : 'Hide preview') : (fr ? 'Afficher le CV' : 'Show résumé')}
          </button>
        </div>
        <div id="resume-preview" hidden={!showPreview}>
          {showPreview && (
            <>
              <a className="text-link resume-open" href={pdfUrl} target="_blank" rel="noopener noreferrer">
                {fr ? 'Ouvrir le PDF dans un nouvel onglet' : 'Open the PDF in a new tab'}
              </a>
              <iframe key={selected} src={pdfUrl} title={pdfTitle} className="resume-pdf" />
            </>
          )}
        </div>
      </div>
    </section>
  );
}
