import { ArrowUpRight } from 'lucide-react';
import { personalInfo } from '../data/content';
import type { Language } from '../types';

const researchInterests = {
  fr: [
    {
      title: 'Apprentissage automatique et incertitude',
      description: 'Évaluer la fiabilité des prévisions lorsque les données sont rares, bruitées ou évoluent dans le temps.',
    },
    {
      title: 'Optimisation sous contraintes',
      description: 'Explorer des méthodes pour allouer des ressources et planifier des activités en tenant compte des coûts, des capacités et des délais.',
    },
    {
      title: 'Optimisation guidée par l’apprentissage',
      description: 'Étudier comment des modèles appris sur des données peuvent aider un solveur à trouver plus vite de bonnes solutions tout en respectant les contraintes.',
    },
  ],
  en: [
    {
      title: 'Machine learning and uncertainty',
      description: 'Assessing how reliable predictions are when data is scarce, noisy, or changes over time.',
    },
    {
      title: 'Constrained optimization',
      description: 'Exploring ways to allocate resources and schedule activities under cost, capacity, and time constraints.',
    },
    {
      title: 'Learning-guided optimization',
      description: 'Studying how learned models can help solvers find good solutions faster while satisfying constraints.',
    },
  ],
};

export function ResearchVision({ lang }: { lang: Language }) {
  const fr = lang === 'fr';
  const subject = fr ? 'Échange sur un projet de thèse CIFRE' : 'Discussion about a CIFRE PhD project';

  return (
    <section id="research" className="section-band research-band" aria-labelledby="research-title">
      <div className="site-shell research-grid">
        <div>
          <p className="section-kicker">{fr ? 'Après le diplôme' : 'After graduation'}</p>
          <h2 id="research-title">{fr ? 'Projet de thèse CIFRE en IA' : 'CIFRE PhD interests in AI'}</h2>
          <p className="section-intro">
            {fr
              ? 'Après le CESI, je souhaite préparer une thèse en intelligence artificielle et recherche opérationnelle, en partenariat avec une entreprise et un laboratoire de recherche.'
              : 'After graduating from CESI, I aim to pursue a PhD in AI and operations research through CIFRE, a French program that pairs an employer with an academic research lab.'}
          </p>
          <a href={`mailto:${personalInfo.email}?subject=${encodeURIComponent(subject)}`} className="text-link">
            {fr ? 'Échanger sur un sujet de thèse' : 'Discuss a PhD topic'} <ArrowUpRight size={16} aria-hidden="true" />
          </a>
        </div>
        <ul className="portfolio-card research-interests" aria-label={fr ? 'Axes de recherche' : 'Research interests'}>
          {researchInterests[lang].map(({ title, description }) => (
            <li key={title}>
              <h3>{title}</h3>
              <p>{description}</p>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
