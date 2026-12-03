import AxeBuilder from '@axe-core/playwright';
import { expect, test, type Page } from '@playwright/test';

async function simular(page: Page, monto: string, cuotas: string) {
  await page.getByLabel('Monto en pesos').fill(monto);
  await page.getByLabel('Número de cuotas').fill(cuotas);
  await page.getByRole('button', { name: 'Calcular' }).click();
}

test.describe('PAY-310 limpiar el simulador', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('PAY-310 limpiar borra el resultado @smoke', async ({ page }) => {
    await simular(page, '120000', '3');
    await expect(page.getByRole('status')).toHaveText('Total: $120.000 en 3 cuotas de $40.000');
    await page.getByRole('button', { name: 'Limpiar' }).click();
    await expect(page.getByLabel('Monto en pesos')).toHaveValue('');
    await expect(page.getByLabel('Número de cuotas')).toHaveValue('');
    await expect(page.getByRole('status')).toBeEmpty();
  });

  test('PAY-310 después de limpiar se puede simular de nuevo', async ({ page }) => {
    await simular(page, '120000', '3');
    await page.getByRole('button', { name: 'Limpiar' }).click();
    await simular(page, '120000', '4');
    await expect(page.getByRole('status')).toHaveText('Total: $127.200 en 4 cuotas de $31.800');
  });

  test('PAY-310 la página cumple WCAG A y AA tras limpiar', async ({ page }) => {
    await simular(page, '120000', '3');
    await page.getByRole('button', { name: 'Limpiar' }).click();
    const resultado = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
    expect(resultado.violations).toEqual([]);
  });
});
