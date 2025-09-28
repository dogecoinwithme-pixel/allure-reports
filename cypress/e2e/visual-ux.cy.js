/// <reference types="cypress" />

describe('🎨 Cypress Visual & User Experience Suite', () => {
  
  beforeEach(() => {
    cy.visit('https://example.com')
  })

  it('should capture visual regression screenshots', () => {
    // Homepage screenshot
    cy.compareScreenshot('homepage-desktop')
    
    // Mobile viewport screenshot
    cy.viewport(375, 667)
    cy.compareScreenshot('homepage-mobile')
    
    // Tablet viewport screenshot
    cy.viewport(768, 1024)
    cy.compareScreenshot('homepage-tablet')
    
    cy.assessThreatLevel('Visual_Regression', 'PASS', 'Screenshots captured for comparison')
  })

  it('should test user interaction flows', () => {
    // Test common user interactions
    cy.get('body').then(($body) => {
      let interactionsPossible = 0
      
      // Check for clickable elements
      if ($body.find('button, a, [onclick]').length > 0) {
        interactionsPossible++
      }
      
      // Check for form inputs
      if ($body.find('input, textarea, select').length > 0) {
        interactionsPossible++
      }
      
      // Check for navigation menus
      if ($body.find('nav, .menu, .navigation').length > 0) {
        interactionsPossible++
      }
      
      if (interactionsPossible >= 2) {
        cy.assessThreatLevel('User_Interaction', 'PASS', `${interactionsPossible} interaction types available`)
      } else {
        cy.assessThreatLevel('User_Interaction', 'MEDIUM', 'Limited user interaction options')
      }
    })
  })

  it('should validate page loading states', () => {
    cy.intercept('**/*', (req) => {
      req.reply((res) => {
        // Add artificial delay to test loading states
        setTimeout(() => res.send(), 100)
      })
    })
    
    cy.visit('https://example.com')
    
    // Check for loading indicators
    cy.get('body').then(($body) => {
      const loadingIndicators = $body.find('[class*="loading"], [class*="spinner"], [class*="skeleton"]')
      
      if (loadingIndicators.length > 0) {
        cy.assessThreatLevel('Loading_States', 'PASS', 'Loading indicators present')
      } else {
        cy.assessThreatLevel('Loading_States', 'LOW', 'No loading indicators detected')
      }
    })
  })

  it('should test form validation and UX', () => {
    cy.get('body').then(($body) => {
      const forms = $body.find('form')
      
      if (forms.length === 0) {
        cy.assessThreatLevel('Form_Validation', 'INFO', 'No forms found on page')
        return
      }
      
      forms.each((index, form) => {
        const $form = Cypress.$(form)
        const requiredInputs = $form.find('input[required], textarea[required], select[required]')
        const submitButton = $form.find('button[type="submit"], input[type="submit"]')
        
        if (requiredInputs.length > 0 && submitButton.length > 0) {
          cy.assessThreatLevel('Form_Validation', 'PASS', `Form ${index + 1} has proper validation structure`)
        } else {
          cy.assessThreatLevel('Form_Validation', 'MEDIUM', `Form ${index + 1} missing validation or submit button`)
        }
      })
    })
  })

  it('should check for broken links and resources', () => {
    let brokenLinks = []
    
    cy.get('a[href]').each(($link) => {
      const href = $link.attr('href')
      
      // Skip external links, anchors, and javascript
      if (href && !href.startsWith('#') && !href.startsWith('javascript:') && !href.startsWith('mailto:')) {
        if (href.startsWith('http') && !href.includes(Cypress.config('baseUrl'))) {
          // External link - skip for now
          return
        }
        
        cy.request({
          url: href,
          failOnStatusCode: false
        }).then((response) => {
          if (response.status >= 400) {
            brokenLinks.push(`${href} (${response.status})`)
          }
        })
      }
    }).then(() => {
      if (brokenLinks.length > 0) {
        cy.assessThreatLevel('Broken_Links', 'HIGH', `Broken links found: ${brokenLinks.join(', ')}`)
      } else {
        cy.assessThreatLevel('Broken_Links', 'PASS', 'No broken links detected')
      }
    })
  })
})
