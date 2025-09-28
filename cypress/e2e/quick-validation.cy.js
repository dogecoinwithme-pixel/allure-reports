/// <reference types="cypress" />

describe('🚀 Cypress Quick Validation Suite', () => {
  
  it('should load example.com successfully', () => {
    cy.visit('https://example.com')
    cy.get('h1').should('contain', 'Example Domain')
    cy.assessThreatLevel('Page_Load', 'PASS', 'Example.com loaded successfully')
  })

  it('should validate HTTPS is working', () => {
    cy.visit('https://example.com')
    cy.location('protocol').should('eq', 'https:')
    cy.assessThreatLevel('HTTPS_Security', 'PASS', 'HTTPS protocol enforced')
  })

  it('should check page title exists', () => {
    cy.visit('https://example.com')
    cy.title().should('not.be.empty')
    cy.title().then((title) => {
      cy.assessThreatLevel('Page_Title', 'PASS', `Page title: ${title}`)
    })
  })

  it('should validate viewport responsiveness', () => {
    const viewports = [
      { width: 375, height: 667, name: 'Mobile' },
      { width: 768, height: 1024, name: 'Tablet' },
      { width: 1920, height: 1080, name: 'Desktop' }
    ]
    
    viewports.forEach(viewport => {
      cy.viewport(viewport.width, viewport.height)
      cy.visit('https://example.com')
      cy.get('h1').should('be.visible')
    })
    
    cy.assessThreatLevel('Responsive_Design', 'PASS', 'All viewports display correctly')
  })

  it('should check for basic accessibility', () => {
    cy.visit('https://example.com')
    
    // Check for proper heading structure
    cy.get('h1').should('exist')
    
    // Check for alt text on images (if any)
    cy.get('img').then(($imgs) => {
      if ($imgs.length > 0) {
        cy.get('img').each(($img) => {
          cy.wrap($img).should('have.attr', 'alt')
        })
      }
    })
    
    cy.assessThreatLevel('Accessibility_Basic', 'PASS', 'Basic accessibility checks passed')
  })

  it('should monitor page performance', () => {
    const startTime = performance.now()
    cy.visit('https://example.com')
    cy.window().then(() => {
      const loadTime = performance.now() - startTime
      if (loadTime < 3000) {
        cy.assessThreatLevel('Performance_Test', 'PASS', `Page loaded in ${loadTime.toFixed(0)}ms`)
      } else {
        cy.assessThreatLevel('Performance_Test', 'FAIL', `Slow load: ${loadTime.toFixed(0)}ms`)
      }
    })
  })

  it('should test network connectivity', () => {
    cy.request('https://jsonplaceholder.typicode.com/posts/1').then((response) => {
      expect(response.status).to.eq(200)
      expect(response.body).to.have.property('id', 1)
      cy.assessThreatLevel('Network_API', 'PASS', 'External API connectivity working')
    })
  })
})
